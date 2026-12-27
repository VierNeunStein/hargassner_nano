"""Tests for fitting an incomplete description of the boiler to its line (issue #4)."""

from __future__ import annotations

import random
import unittest

from custom_components.hargassner_nano.fitting import MAX_UNDESCRIBED, fit_daqprj, undescribed_values
from custom_components.hargassner_nano.layout import (
    Layout,
    LayoutError,
    builtin_layouts,
    parse_daqprj,
    repair_characters,
)
from custom_components.hargassner_nano.layout_data import BUILTIN_LAYOUTS
from custom_components.hargassner_nano.model import resolve_binary_sensors, resolve_sensors
from custom_components.hargassner_nano.texts import preview_lines, undescribed_line

from .telegrams import NANO2_LINES, NANO4_LINE

NANO2 = tuple(NANO2_LINES[0].split()[1:])
NANO4 = tuple(NANO4_LINE.split()[1:])


def describe(layout: Layout, leave_out: set[str] | frozenset[str] = frozenset()) -> str:
    """Write the definition of a layout as a boiler would that does not list some channels."""
    channels = [channel for channel in layout.analog if channel.name not in leave_out]
    text = "<DAQPRJ><ANALOG>"
    for index, channel in enumerate(channels):
        decimals = "" if channel.decimals is None else f" dop='{channel.decimals}'"
        text += f"<CHANNEL id='{index}' name='{channel.name}' unit='{channel.unit or ''}'{decimals}/>"
    text += "</ANALOG><DIGITAL>"
    for bit in layout.digital:
        text += f"<CHANNEL id='{bit.word}' bit='{bit.bit}' name='{bit.name}'/>"
    return text + "</DIGITAL></DAQPRJ>"


def positions(layout: Layout) -> dict[str, tuple[int, ...]]:
    """Where the values of the entities are."""
    result = {item.spec.key: (item.channel.index,) for item in resolve_sensors(layout)}
    for item in resolve_binary_sensors(layout):
        if item.channel is not None:
            result[item.spec.key] = (item.channel.word, item.channel.bit)
    return result


# What the Nano.4 of issue #4 writes to its SD card: three of its values are missing.
NANO4_LAYOUT = builtin_layouts()["nano4_v14_1_q"]
NANO4_ORIGINAL = describe(NANO4_LAYOUT, {"dummy1", "dummy2", "dummy3"})


class FitTest(unittest.TestCase):
    def test_original_description_of_the_nano4(self) -> None:
        self.assertEqual(parse_daqprj(NANO4_ORIGINAL, key="x", title="x").value_count, 174)
        layout, definition = fit_daqprj(NANO4_ORIGINAL, NANO4)
        self.assertEqual(layout.value_count, 177)
        self.assertEqual(positions(layout), positions(NANO4_LAYOUT))
        self.assertEqual(undescribed_values(NANO4_ORIGINAL, definition), 3)
        # Every channel that kept its name is where the built-in layout has it.
        for channel in layout.analog:
            if not channel.is_placeholder:
                self.assertEqual(channel.name, NANO4_LAYOUT.analog[channel.index].name)
        self.assertEqual(sum(channel.is_placeholder for channel in layout.analog), 12)

    def test_stored_definition_gives_the_same_layout(self) -> None:
        layout, definition = fit_daqprj(NANO4_ORIGINAL, NANO4, title="x")
        again = parse_daqprj(definition, key="custom", title="x", digital_words=layout.digital_words)
        self.assertEqual(again, layout)
        self.assertEqual(fit_daqprj(definition, NANO4, title="x"), (layout, definition))

    def test_fitting_definition_is_not_changed(self) -> None:
        for key, line in (("nano2_124", NANO2), ("nano4_v14_1_q", NANO4)):
            text = BUILTIN_LAYOUTS[key][1]
            layout, definition = fit_daqprj(text, line)
            self.assertIs(definition, text)
            self.assertEqual(undescribed_values(text, definition), 0)
            self.assertEqual(positions(layout), positions(builtin_layouts()[key]))

    def test_definition_of_another_firmware_is_rejected(self) -> None:
        for key, (_, text) in BUILTIN_LAYOUTS.items():
            for own, line in (("nano2_124", NANO2), ("nano4_v14_1_q", NANO4)):
                if key == own:
                    continue
                with self.subTest(layout=key, boiler=own):
                    try:
                        layout, _ = fit_daqprj(text, line)
                    except LayoutError as err:
                        self.assertEqual(err.reason, "count_mismatch")
                    else:
                        # Accepted is fine only if every entity reads the right value.
                        right = positions(builtin_layouts()[own])
                        for name, position in positions(layout).items():
                            self.assertEqual(position, right.get(name), name)

    def test_uncertain_place_of_an_entity_is_rejected(self) -> None:
        # Behind the first part: the missing value is next to one of the same format.
        for name in ("TRA_3", "TRs_3"):
            with self.subTest(missing=name), self.assertRaises(LayoutError) as caught:
                fit_daqprj(describe(NANO4_LAYOUT, {name}), NANO4)
            self.assertEqual(caught.exception.reason, "count_mismatch")

    def test_unknown_first_part_is_rejected(self) -> None:
        for name in ("TK", "TRL", "O2", "TRG", "TPm", "Lagerstand", "TA Gem."):
            with self.subTest(missing=name), self.assertRaises(LayoutError) as caught:
                fit_daqprj(describe(NANO4_LAYOUT, {name}), NANO4)
            self.assertEqual(caught.exception.reason, "count_mismatch")

    def test_too_many_missing_values_are_rejected(self) -> None:
        names = [f"Anf. HKR{number}" for number in range(MAX_UNDESCRIBED + 1)]
        fit_daqprj(describe(NANO4_LAYOUT, set(names[:-1])), NANO4)
        with self.assertRaises(LayoutError):
            fit_daqprj(describe(NANO4_LAYOUT, set(names)), NANO4)

    def test_other_errors_are_passed_on(self) -> None:
        with self.assertRaises(LayoutError) as caught:
            fit_daqprj("hello", NANO4)
        self.assertEqual(caught.exception.reason, "no_analog_section")

    def test_never_a_wrong_value(self) -> None:
        # Leave random channels out: the result has to be right or an error, never wrong.
        rng = random.Random(4)
        accepted = 0
        for layout, line in ((builtin_layouts()["nano2_124"], NANO2), (NANO4_LAYOUT, NANO4)):
            right = positions(layout)
            for _ in range(150):
                missing = {channel.name for channel in rng.sample(layout.analog[57:], rng.randint(1, 4))}
                try:
                    fitted, _ = fit_daqprj(describe(layout, missing), line)
                except LayoutError:
                    continue
                accepted += 1
                for name, position in positions(fitted).items():
                    self.assertEqual(position, right[name], (name, missing))
                for channel in fitted.analog:
                    if not channel.is_placeholder:
                        self.assertEqual(channel.name, layout.analog[channel.index].name, missing)
        self.assertGreater(accepted, 20)


class DamagedCharactersTest(unittest.TestCase):
    TEXT = "<CHANNEL name='Störungs Nr'/><CHANNEL name='Füllgrad' unit='°C'/>"

    def test_wrong_character_sets_are_repaired(self) -> None:
        for written_as, shown_as in (("cp1252", "mac_roman"), ("cp1252", "cp850"), ("cp1252", "cp437"), ("utf-8", "cp1252")):
            with self.subTest(shown_as=shown_as):
                damaged = self.TEXT.encode(written_as).decode(shown_as)
                self.assertNotEqual(damaged, self.TEXT)
                self.assertEqual(repair_characters(damaged), self.TEXT)

    def test_other_text_is_not_touched(self) -> None:
        for text in (self.TEXT, "Störung", "", self.TEXT.replace("°", "\ufffd")):
            self.assertEqual(repair_characters(text), text)

    def test_unit_is_recognised_even_if_the_text_cannot_be_repaired(self) -> None:
        for shown, unit in (("\ufffdC", "°C"), ("∞C", "°C"), ("Â°C", "°C"), ("°C", "°C"), ("%", "%"), ("", None)):
            text = f"<ANALOG><CHANNEL id='0' name='A' unit='{shown}'/></ANALOG>"
            self.assertEqual(parse_daqprj(text, key="x", title="x").analog[0].unit, unit, shown)

    def test_block_copied_on_a_mac(self) -> None:
        damaged = NANO4_ORIGINAL.encode("cp1252").decode("mac_roman")
        self.assertIn("Stˆrungs Nr", damaged)
        # Also without the repair, all entities are found.
        self.assertEqual(positions(fit_daqprj(damaged, NANO4)[0]), positions(NANO4_LAYOUT))
        self.assertEqual(repair_characters(damaged), NANO4_ORIGINAL)


class PreviewTest(unittest.TestCase):
    def test_installed_circuits_are_shown(self) -> None:
        lines = preview_lines(NANO4_LAYOUT, NANO4_LAYOUT.decode(NANO4), "de")
        self.assertIn("Kesseltemperatur: 71.5 °C", lines)
        self.assertIn("Vorlauf Heizkreis 1: nicht angeschlossen", lines)
        self.assertIn("Vorlauf Heizkreis 3: 44.8 °C", lines)
        self.assertIn("Boiler 2 (Warmwasser): 42.5 °C", lines)
        self.assertIn("Boiler 3 (Warmwasser): 47.4 °C", lines)
        self.assertFalse(any("Boiler A" in line or "Boiler B" in line for line in lines))
        self.assertFalse(any("Heizkreis 2" in line for line in lines))

    def test_undescribed_line(self) -> None:
        self.assertTrue(undescribed_line(3, "de").startswith("3 Werte"))
        self.assertTrue(undescribed_line(3, "en").startswith("3 values"))


if __name__ == "__main__":
    unittest.main()
