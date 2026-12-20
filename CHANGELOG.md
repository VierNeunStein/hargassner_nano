# Changelog

## 2.2.0 (2026-12-20)

### Added

- Animated dashboard, built into the integration: *Settings → Dashboards → Add dashboard →
  Hargassner heating*. It is built from the entities of the boiler; parts without entities
  are left out. No resource and no other card has to be installed.
- Five cards for other dashboards, with a visual editor: heating system, boiler, buffer and
  hot water, heating circuits, pellets. In English and German, for light and dark themes,
  and without movement if the device is set to reduce motion.

### Changed

- Manifest: `frontend` and `http` are dependencies, for the dashboard.
- CI: the cards are checked in a browser, in all boiler states and from 320 px width.

## 2.1.0 (2026-12-15)

### Added

- The repair notice after a firmware update fixes the entry itself: it reads the boiler,
  detects the new layout and shows a few decoded values. After confirming, the entry
  uses that layout and reloads. If no single built-in layout fits, the notice points to
  *Reconfigure*, as before.
- Repair notice when the boiler is reached through a public IPv4 address. Its port 23
  is then open to the internet, without a password. The entry keeps working.

### Changed

- README: installing through the HACS search comes first; the integration is in the
  HACS default list, so no custom repository is needed.
- Manifest: `repairs` is a dependency, for the fix flow.

## 2.0.1 (2026-12-06)

### Changed

- Manifest: `categories` and `connectivity` for the Marketplace filters.
- CI: the HACS check runs without ignored checks (the icon already ships in `brand/`).

## 2.0.0 (2026-11-16)

The integration now works with other firmware versions than the author's and is ready
for HACS.

### Added

- 15 built-in layouts for Nano.2, Nano-PK, Classic and HSV firmware versions. Version
  1.1.0 only accepted lines with 125 fields.
- Setup detects the layout of the boiler and shows decoded values to compare with the
  display before the entry is created.
- Any other firmware can be used by pasting the `DAQPRJ` block from a log file the
  boiler writes to its SD card.
- Reconfigure: change the address or detect the layout again after a firmware update.
- Repair notice when the boiler starts sending a different format.
- Entities for heating circuits A, 2 to 6 and B, room temperatures, hot water charging
  pump and pellet energy (kWh, for the energy dashboard).
- Option to create a disabled diagnostic entity for every other channel of the boiler.
- Diagnostics download without the boiler's address.
- English translation. Entity names and boiler states follow the language of the user.
- About 70 fault numbers are shown as text (German or English, depending on the
  language of the server).
- `tools/capture.py` shows what a boiler sends, without Home Assistant.
- Tests, GitHub workflows and HACS metadata.

### Changed

- **Breaking:** the state of *Boiler state* is a key such as `full_firing` that Home
  Assistant translates. It used to be German text.
- **Breaking:** the attributes `stoerungsnummer` and `beschreibung` are now `code` and
  `description`.
- Entities of parts that are not installed are created disabled instead of showing
  "unknown".
- The update interval is set in the options only. The value of existing entries is
  kept.
- New entries are named by the user instead of "Hargassner Nano (address)".
- Home Assistant 2025.10 or newer is required.

Existing entries keep working. All 25 entities of version 1.1.0 keep their unique ids.

## 1.1.0 (2026-11-15)

- Values are read from the correct fields. Version 1.0.0 read almost every value from
  the wrong position.
- Lines with an unexpected number of fields are rejected instead of shown.
- The stream is read line by line instead of in blocks of 1024 bytes.
- The fault sensor works.
- New entities: output, residual oxygen, boiler target temperature, return, combustion
  chamber, buffer charge level, hot water tank, fault text, heating circuit pump 1,
  return / buffer pump.
- A changed update interval takes effect.
- Probes that are not installed are reported as unknown.

## 1.0.0

- First version.
