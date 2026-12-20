"""Serves the test page of the dashboard cards. No packages needed.

Run it from the repository root and open the address it prints::

    python -m tests_frontend.server

The page simulates Home Assistant with invented values. The entities come from ``model.py``
and the names from the translations, so the cards see what the integration really provides.
"""

from __future__ import annotations

from http import HTTPStatus
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
import os
from pathlib import Path
import queue

from tests import COMPONENT_DIR  # also makes model.py importable without Home Assistant

from custom_components.hargassner_nano.model import BINARY_SENSORS, PELLET_ENERGY_KEY, SENSORS

HERE = Path(__file__).resolve().parent
PORT = 9123
# Optional folder with Roboto-*.woff2, the font of Home Assistant, if it is not installed.
FONT_DIR = os.environ.get("ROBOTO_DIR")
WEIGHTS = {400: "Regular", 500: "Medium", 700: "Bold"}


def model() -> dict[str, list[dict[str, str | None]]]:
    """Every entity the integration can create."""
    result = {
        platform: [
            {
                "key": spec.key,
                "kind": spec.kind.value,
                "translation_key": spec.name_key,
                "circuit": spec.circuit,
            }
            for spec in specs
        ]
        for platform, specs in (("sensor", SENSORS), ("binary_sensor", BINARY_SENSORS))
    }
    result["sensor"].append(
        {"key": PELLET_ENERGY_KEY, "kind": "energy", "translation_key": PELLET_ENERGY_KEY, "circuit": None}
    )
    return result


def font_css() -> str:
    """Style sheet that loads the font from FONT_DIR."""
    if not FONT_DIR:
        return ""
    return "".join(
        f'@font-face{{font-family:Roboto;font-weight:{weight};src:url("/fonts/Roboto-{name}.woff2")}}'
        for weight, name in WEIGHTS.items()
    )


class Handler(SimpleHTTPRequestHandler):
    """Serves the page, the cards and the data for the simulation."""

    # Some Windows installations register another type for .js, which browsers refuse.
    extensions_map = {".html": "text/html; charset=utf-8", ".js": "text/javascript; charset=utf-8"}
    folders = {"/cards/": COMPONENT_DIR / "frontend", "/names/": COMPONENT_DIR / "translations"}

    def translate_path(self, path: str) -> str:
        path = path.partition("?")[0]
        folders = {**self.folders, **({"/fonts/": Path(FONT_DIR)} if FONT_DIR else {})}
        for prefix, folder in folders.items():
            if path.startswith(prefix):
                return str(folder / Path(path).name)
        return str(HERE / (Path(path).name or "page.html"))

    def do_GET(self) -> None:
        if self.path == "/model.json":
            self._send(json.dumps(model()), "application/json")
        elif self.path == "/fonts.css":
            self._send(font_css(), "text/css")
        else:
            super().do_GET()

    def do_POST(self) -> None:
        """Take the result of the checks from the page."""
        body = self.rfile.read(int(self.headers["Content-Length"]))
        self.server.results.put(json.loads(body))
        self._send("", "text/plain")

    def _send(self, text: str, content_type: str) -> None:
        data = text.encode()
        self.send_response(HTTPStatus.OK)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def end_headers(self) -> None:
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def log_message(self, *args: object) -> None:
        pass


class Server(ThreadingHTTPServer):
    """Local server; a port of 0 takes any free one."""

    daemon_threads = True

    def __init__(self, port: int = 0) -> None:
        super().__init__(("127.0.0.1", port), Handler)
        self.results: queue.Queue[dict] = queue.Queue()
        self.url = f"http://127.0.0.1:{self.server_address[1]}/"


if __name__ == "__main__":
    server = Server(PORT)
    print(f"Test page: {server.url} (Ctrl+C to stop)", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
