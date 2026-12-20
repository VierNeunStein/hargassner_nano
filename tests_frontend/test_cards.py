"""Runs the checks of the test page in a headless browser (Chrome, Chromium or Edge)."""

from __future__ import annotations

import os
from pathlib import Path
import queue
import shutil
import subprocess
import tempfile
import threading
import unittest

from .server import Server

TIMEOUT = 300  # seconds
BROWSERS = ("google-chrome", "chromium", "chromium-browser", "microsoft-edge")
WINDOWS_BROWSERS = ("Google/Chrome/Application/chrome.exe", "Microsoft/Edge/Application/msedge.exe")


def find_browser() -> str | None:
    """Path of a browser; the environment variable BROWSER_PATH has priority."""
    if path := os.environ.get("BROWSER_PATH"):
        return path
    for name in BROWSERS:
        if path := shutil.which(name):
            return path
    for folder in (os.environ.get("PROGRAMFILES"), os.environ.get("PROGRAMFILES(X86)")):
        for name in WINDOWS_BROWSERS:
            if folder and (Path(folder) / name).is_file():
                return str(Path(folder) / name)
    return None


class CardsTest(unittest.TestCase):
    """All checks run in one page; every problem it reports is listed."""

    def test_cards(self) -> None:
        browser = find_browser()
        if browser is None:
            self.fail("No Chrome, Chromium or Edge found. Set BROWSER_PATH.")
        with Server() as server, tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as profile:
            threading.Thread(target=server.serve_forever, daemon=True).start()
            command = [
                browser,
                "--headless=new",
                "--no-first-run",
                "--disable-extensions",
                "--disable-gpu",
                "--remote-debugging-port=0",
                "--window-size=1300,900",
                f"--user-data-dir={profile}",
            ]
            if os.environ.get("CI"):
                # The sandbox of Chrome does not start on every CI runner; the page is our own.
                command.append("--no-sandbox")
            command.append(f"{server.url}?check")
            process = subprocess.Popen(command, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            try:
                result = server.results.get(timeout=TIMEOUT)
            except queue.Empty:
                self.fail(f"The page did not answer within {TIMEOUT} seconds.")
            finally:
                process.terminate()
                process.wait(30)
                server.shutdown()
        self.assertGreater(result["cards"], 1000)
        lines = [f"{item['text']}\n    {item['count']} times, first: {item['first']}" for item in result["problems"]]
        if lines:
            self.fail(f"{len(lines)} problems:\n" + "\n".join(lines))


if __name__ == "__main__":
    unittest.main()
