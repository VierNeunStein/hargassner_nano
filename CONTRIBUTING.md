# Contributing

Reports about firmware versions are the most valuable contribution: a layout that
works, one that shows wrong values, or the `DAQPRJ` block of a firmware that is not
built in. Please use the *Firmware layout* issue form.

## Layout of the code

Everything in `custom_components/hargassner_nano`:

| File | Purpose |
|---|---|
| `client.py` | Reads a line from the boiler. Never sends anything. |
| `layout.py` | Parses `DAQPRJ` definitions, decodes lines, detects the layout of a line. |
| `fitting.py` | Fits a pasted definition to a line with values the definition does not list. |
| `layout_data.py` | The built-in `DAQPRJ` definitions. |
| `model.py` | Which entities exist for a layout and how their values are derived. |
| `texts.py` | Fault texts and the value preview of the setup dialog. |
| `frontend/hargassner-nano.js` | The dashboard: cards, editor and strategy. Plain JavaScript, no build step. |
| the rest | Home Assistant: config flow, coordinator, entities, diagnostics, translations. |

The Python files above do not import Home Assistant, so they can be tested and used
without it.

## Adding a layout

1. Add an entry to `BUILTIN_LAYOUTS` in `layout_data.py`: a key, a title that ends
   with `(N values)` and the `DAQPRJ` block exactly as the boiler wrote it. `N` is the
   number of analog channels plus the number of status words. If the boiler sends more
   values than its block describes, add channels called `dummy1`, `dummy2`, ... where they
   belong and say so in a comment. `tools/capture.py --daqprj` shows where they are.
2. Add the key and `N` to `VALUE_COUNTS` in `tests/test_layout.py`.
3. Add a row to the tables in `README.md` and `README.de.md`.

Never rename a key or change the channel order of an existing layout. Config entries
refer to layouts by key, and a changed order would move values between entities on
every installation that uses the layout. Add a new entry instead.

## Adding an entity

Add a `SensorSpec` or `BinarySpec` to `model.py`, naming the channel as it appears in
the `DAQPRJ` definitions, and its name to `translations/en.json` and
`translations/de.json`. Keys are part of the unique ids and must not be renamed.

To show it on the dashboard, read it by its key in `frontend/hargassner-nano.js` and add
the key to `DETAIL_GROUPS`. A value that is missing must look unknown, never "off" or "fine".
All drawings are made for this project. Please do not add graphics or logos of Hargassner.

## Tests

```bash
python -m unittest discover -s tests -t .
```

These tests cover the protocol code and need no packages.

The tests in `tests_ha` run the integration inside Home Assistant: config flow,
reconfigure and options, setup and migration of 1.x entries, repairs, diagnostics and
the entities. The boiler is simulated. They need Python 3.14 and Linux or macOS (Home
Assistant does not run on Windows; WSL works):

```bash
pip install -r requirements_test.txt
python -m pytest tests_ha
```

Run the two test folders separately: Home Assistant's test plugin blocks the network
sockets that `tests/test_client.py` uses.

The dashboard cards are tested in a headless Chrome, Chromium or Edge, with a simulated
Home Assistant: every card in every boiler state, width and language. No packages are
needed, only the font Roboto (or the folder of its `.woff2` files in `ROBOTO_DIR`):

```bash
python -m unittest tests_frontend.test_cards
```

To look at the cards, start the test page and open the address it prints:

```bash
python -m tests_frontend.server
```

The GitHub workflow runs all three, plus Home Assistant's `hassfest` and the HACS validation.

To see what a real boiler sends:

```bash
python tools/capture.py 192.168.1.50 --all
```
