# Changelog

## Unreleased

### Fixed

- The combustion chamber temperature no longer shows a constant 1000 °C if the boiler has no such
  probe, like the Eco-HK ([issue #7](https://github.com/VierNeunStein/hargassner_nano/issues/7)).
  The entity is created disabled; an existing one becomes *unknown* and can be disabled.

## 2.4.1 (2027-01-02)

### Fixed

- A Nano.2 that sends the target temperatures of the heating circuits, hot water tanks and
  buffer with a decimal (`45.0` instead of `45`) is detected during setup again. Existing
  entries were not affected.

## 2.4.0 (2027-01-02)

### Added

- Built-in layout for the Eco-HK with V30.0HAR.e1 (144 values), detected during setup
  ([issue #7](https://github.com/VierNeunStein/hargassner_nano/issues/7)). Thanks to Mickl312
  for the data.
- Boiler states of the Eco-HK and Eco-PK, which number them differently from the Nano: 5 is
  full firing there, not ignition. New states are ignition test, burning out, safety
  temperature limiter, manual mode and emergency log wood mode. This also applies to a pasted
  `DAQPRJ` block of such a boiler.
- The buffer charge level is also found if the boiler calls it `Pufferfüllgrad`.

## 2.3.2 (2027-01-01)

### Fixed

- Damaged lines with absurdly long numbers, and definitions with an odd number of decimals, no
  longer raise an unexpected error.

## 2.3.1 (2026-12-27)

### Fixed

- The pump of heating circuit 1 is created disabled if circuit 1 has no flow probe but another
  circuit has one. Until now it was always enabled, so the dashboard showed a circuit 1 that
  does not exist ([issue #4](https://github.com/VierNeunStein/hargassner_nano/issues/4)).
  Boilers with a single circuit without a probe keep the pump.

This applies to new entries. An existing entry is not changed: disable the entity *Heating
circuit 1 pump* if the boiler has no circuit 1.

## 2.3.0 (2026-12-27)

### Added

- Built-in layout for the Nano.4 with V14.1HAR.q (177 values), detected during setup
  ([issue #4](https://github.com/VierNeunStein/hargassner_nano/issues/4)). Thanks to Lackii
  for the data.
- Entities for the hot water tanks A, 2, 3 and B: temperature and charging pump. They are
  enabled if the probe is installed and appear on the dashboard by themselves. Until now, only
  tank 1 was supported. If you had enabled the raw channel of such a tank (`TB2`, `BP2`, ...),
  its entity keeps its id and history.
- A pasted `DAQPRJ` block may lack up to eight values that the boiler sends. Their places are
  detected from the number formats of the line. If a value of an entity would not be certain,
  the block is rejected as before.
- *Reconfigure* shows the custom definition in use, so it can be corrected by hand. The README
  describes how to complete a block.
- Umlauts and degree signs of a block that was opened with the wrong character set are
  repaired, for example `∞C` and `Stˆrungs Nr` from a Mac.
- The value check of the setup also shows the other installed heating circuits and hot water
  tanks, not only circuit 1 and tank 1.

### Changed

- Optional entities of all other channels show `°C` even if the pasted block contains a damaged
  degree sign.
- CI: the Home Assistant tests run again with the version of `habluetooth` they need, and the
  dashboard cards are also checked with the values of the Nano.4.

Existing entries keep working and all entities keep their ids. An entry with a definition
that was completed by hand can stay as it is or change to the new layout with *Reconfigure*.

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
