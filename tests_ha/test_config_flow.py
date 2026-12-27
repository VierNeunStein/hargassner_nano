"""Tests of the config flow, the reconfigure flow and the options flow."""

from __future__ import annotations

import re
from unittest.mock import patch

import pytest
from pytest_homeassistant_custom_component.common import MockConfigEntry

from custom_components.hargassner_nano.client import CannotConnect, NoTelegram
from custom_components.hargassner_nano.const import (
    CONF_CUSTOM_DAQPRJ,
    CONF_DIGITAL_WORDS,
    CONF_LAYOUT,
    CONF_PELLET_ENERGY,
    CONF_RAW_CHANNELS,
    DOMAIN,
    LAYOUT_CUSTOM,
)
from custom_components.hargassner_nano.layout import builtin_layouts, matching_layouts
from custom_components.hargassner_nano.layout_data import BUILTIN_LAYOUTS
from homeassistant.config_entries import SOURCE_USER, ConfigEntryState
from homeassistant.const import CONF_HOST, CONF_NAME, CONF_PORT, CONF_SCAN_INTERVAL
from homeassistant.core import HomeAssistant
from homeassistant.data_entry_flow import FlowResultType, InvalidData
from homeassistant.helpers import entity_registry as er

from .conftest import HOST, NANO2_VALUES, NANO4_VALUES, PORT, FakeBoiler, setup_entry

USER_INPUT = {CONF_NAME: "Heizung", CONF_HOST: HOST, CONF_PORT: PORT}

# A boiler with an unknown firmware: five analog values and one status word.
CUSTOM_VALUES = ("7", "65", "1", "2", "3", "0")
CUSTOM_DAQPRJ = (
    "<DAQPRJ><ANALOG>"
    '<CHANNEL id="0" name="ZK" dop="0"/>'
    '<CHANNEL id="1" name="TK" dop="0"/>'
    '<CHANNEL id="2" name="X2" dop="0"/>'
    '<CHANNEL id="3" name="X3" dop="0"/>'
    '<CHANNEL id="4" name="X4" dop="0"/>'
    "</ANALOG><DIGITAL>"
    '<CHANNEL id="0" bit="0" name="Störung"/>'
    "</DIGITAL></DAQPRJ>"
)


# The Nano.4 of issue #4: with the three values its own description does not list, ...
NANO4_COMPLETE = BUILTIN_LAYOUTS["nano4_v14_1_q"][1].strip()


def _nano4_original() -> str:
    """... and as the boiler writes it to the SD card, without them."""
    lines = [line for line in NANO4_COMPLETE.splitlines() if 'name="dummy' not in line]
    number = 0
    for index, line in enumerate(lines):
        if line == "</ANALOG>":
            break
        if line.startswith("<CHANNEL"):
            lines[index] = re.sub(r'id="\d+"', f'id="{number}"', line)
            number += 1
    return "\n".join(lines)


async def _start(hass: HomeAssistant, user_input: dict = USER_INPUT) -> dict:
    result = await hass.config_entries.flow.async_init(DOMAIN, context={"source": SOURCE_USER})
    assert result["type"] is FlowResultType.FORM
    assert result["step_id"] == "user"
    return await hass.config_entries.flow.async_configure(result["flow_id"], user_input)


async def test_user_flow(hass: HomeAssistant, boiler: FakeBoiler) -> None:
    """The layout is detected, the values are shown and the entry is created."""
    result = await _start(hass)
    assert result["type"] is FlowResultType.MENU
    assert result["step_id"] == "confirm"
    assert result["menu_options"] == ["finish", "layout", "custom"]
    placeholders = result["description_placeholders"]
    assert placeholders["layout"] == "Nano.2 (124 values)"
    assert placeholders["count"] == "124"
    assert "- Boiler temperature: 63.9 °C" in placeholders["preview"]
    assert "- Boiler state: Off" in placeholders["preview"]

    result = await hass.config_entries.flow.async_configure(result["flow_id"], {"next_step_id": "finish"})
    assert result["type"] is FlowResultType.CREATE_ENTRY
    assert result["title"] == "Heizung"
    assert result["data"] == {CONF_HOST: HOST, CONF_PORT: PORT, CONF_LAYOUT: "nano2_124"}
    assert result["result"].unique_id == f"{HOST}:{PORT}"
    await hass.async_block_till_done()
    assert result["result"].state is ConfigEntryState.LOADED


async def test_user_flow_strips_input(hass: HomeAssistant, boiler: FakeBoiler) -> None:
    """Spaces around the address are removed and an empty name gets the default."""
    result = await _start(hass, {CONF_NAME: "  ", CONF_HOST: f" {HOST} ", CONF_PORT: PORT})
    result = await hass.config_entries.flow.async_configure(result["flow_id"], {"next_step_id": "finish"})
    assert result["type"] is FlowResultType.CREATE_ENTRY
    assert result["title"] == "Hargassner"
    assert result["data"][CONF_HOST] == HOST


@pytest.mark.parametrize(
    ("error", "reason"),
    [(CannotConnect("refused"), "cannot_connect"), (NoTelegram("no pm line"), "no_telegram")],
)
async def test_user_flow_errors(hass: HomeAssistant, boiler: FakeBoiler, error: Exception, reason: str) -> None:
    """Connection problems are shown in the form, and the user can try again."""
    boiler.error = error
    result = await _start(hass)
    assert result["type"] is FlowResultType.FORM
    assert result["errors"] == {"base": reason}

    boiler.error = None
    result = await hass.config_entries.flow.async_configure(result["flow_id"], USER_INPUT)
    assert result["type"] is FlowResultType.MENU
    result = await hass.config_entries.flow.async_configure(result["flow_id"], {"next_step_id": "finish"})
    assert result["type"] is FlowResultType.CREATE_ENTRY


async def test_user_flow_already_configured(hass: HomeAssistant, boiler: FakeBoiler, entry: MockConfigEntry) -> None:
    """The same address and port cannot be set up twice."""
    entry.add_to_hass(hass)
    result = await _start(hass)
    assert result["type"] is FlowResultType.ABORT
    assert result["reason"] == "already_configured"
    assert boiler.reads == []


async def test_user_flow_choose_layout(hass: HomeAssistant, boiler: FakeBoiler) -> None:
    """If several layouts have the length of the line, the user chooses one."""
    layouts = builtin_layouts()
    first, second = layouts["nano2_v14_1_q1"], layouts["nano_pk_v14_0_q"]
    assert first.value_count == second.value_count
    # Zeros fit neither layout exactly (both have channels with two decimals).
    boiler.values = ("0",) * first.value_count
    assert all(problems for _, problems in matching_layouts(boiler.values))

    result = await _start(hass)
    assert result["type"] is FlowResultType.FORM
    assert result["step_id"] == "layout"
    assert result["description_placeholders"] == {"count": str(first.value_count)}

    result = await hass.config_entries.flow.async_configure(result["flow_id"], {CONF_LAYOUT: second.key})
    assert result["type"] is FlowResultType.MENU
    assert result["description_placeholders"]["layout"] == second.title

    # Back to the selection and choose the other one
    result = await hass.config_entries.flow.async_configure(result["flow_id"], {"next_step_id": "layout"})
    assert result["step_id"] == "layout"
    result = await hass.config_entries.flow.async_configure(result["flow_id"], {CONF_LAYOUT: first.key})
    result = await hass.config_entries.flow.async_configure(result["flow_id"], {"next_step_id": "finish"})
    assert result["type"] is FlowResultType.CREATE_ENTRY
    assert result["data"][CONF_LAYOUT] == first.key


async def test_user_flow_custom_definition(hass: HomeAssistant, boiler: FakeBoiler) -> None:
    """An unknown length leads to the DAQPRJ step, which checks the pasted block."""
    boiler.values = CUSTOM_VALUES
    result = await _start(hass)
    assert result["type"] is FlowResultType.FORM
    assert result["step_id"] == "custom"
    assert result["description_placeholders"]["count"] == "6"

    result = await hass.config_entries.flow.async_configure(result["flow_id"], {CONF_CUSTOM_DAQPRJ: "not a block"})
    assert result["errors"] == {"base": "invalid_daqprj"}

    # A block of another firmware that describes more values than the boiler sends
    too_long = CUSTOM_DAQPRJ.replace("</ANALOG>", '<CHANNEL id="5" name="X5" dop="0"/></ANALOG>')
    result = await hass.config_entries.flow.async_configure(result["flow_id"], {CONF_CUSTOM_DAQPRJ: too_long})
    assert result["errors"] == {"base": "count_mismatch"}

    # A whole DAQ file may be pasted; the block is cut out of it.
    pasted = f"header line\n{CUSTOM_DAQPRJ}\n1;2;3;4\n"
    result = await hass.config_entries.flow.async_configure(result["flow_id"], {CONF_CUSTOM_DAQPRJ: pasted})
    assert result["type"] is FlowResultType.MENU
    assert result["menu_options"] == ["finish", "custom"]
    assert "- Boiler temperature: 65 °C" in result["description_placeholders"]["preview"]

    result = await hass.config_entries.flow.async_configure(result["flow_id"], {"next_step_id": "finish"})
    assert result["type"] is FlowResultType.CREATE_ENTRY
    assert result["data"] == {
        CONF_HOST: HOST,
        CONF_PORT: PORT,
        CONF_LAYOUT: LAYOUT_CUSTOM,
        CONF_CUSTOM_DAQPRJ: CUSTOM_DAQPRJ,
        CONF_DIGITAL_WORDS: 1,
    }
    await hass.async_block_till_done()
    assert result["result"].state is ConfigEntryState.LOADED


async def test_user_flow_nano4(hass: HomeAssistant, boiler: FakeBoiler) -> None:
    """The Nano.4 is detected without any description."""
    boiler.values = NANO4_VALUES
    result = await _start(hass)
    assert result["step_id"] == "confirm"
    assert result["menu_options"] == ["finish", "layout", "custom"]
    assert result["description_placeholders"]["layout"] == "Nano.4, V14.1HAR.q (177 values)"
    assert "- Flow heating circuit 3: 44.8 °C" in result["description_placeholders"]["preview"]

    result = await hass.config_entries.flow.async_configure(result["flow_id"], {"next_step_id": "finish"})
    assert result["data"] == {CONF_HOST: HOST, CONF_PORT: PORT, CONF_LAYOUT: "nano4_v14_1_q"}
    await hass.async_block_till_done()
    assert result["result"].state is ConfigEntryState.LOADED
    assert hass.states.get("sensor.heizung_heating_circuit_3_flow_temperature").state == "44.8"
    assert hass.states.get("binary_sensor.heizung_heating_circuit_3_pump").state == "on"
    assert hass.states.get("sensor.heizung_pellet_consumption").state == "7072"
    assert hass.states.get("sensor.heizung_hot_water_tank_2_temperature").state == "42.5"
    assert hass.states.get("sensor.heizung_hot_water_tank_3_temperature").state == "47.4"
    assert hass.states.get("binary_sensor.heizung_hot_water_tank_2_charging_pump").state == "off"
    assert hass.states.get("sensor.heizung_hot_water_tank_temperature") is None
    # Circuit 1 does not exist: its pump is created disabled.
    assert hass.states.get("binary_sensor.heizung_heating_circuit_1_pump") is None
    assert er.async_get(hass).async_get("binary_sensor.heizung_heating_circuit_1_pump").disabled_by is not None


async def test_user_flow_incomplete_definition(hass: HomeAssistant, boiler: FakeBoiler) -> None:
    """A firmware that is not built in and does not describe all of its values.

    The block is pasted as in issue #4: copied on a Mac, which damages the umlauts.
    """
    boiler.values = NANO4_VALUES
    with patch("custom_components.hargassner_nano.config_flow.matching_layouts", return_value=[]):
        result = await _start(hass)
    assert result["step_id"] == "custom"
    damaged = _nano4_original().encode("cp1252").decode("mac_roman")
    assert "∞C" in damaged
    result = await hass.config_entries.flow.async_configure(result["flow_id"], {CONF_CUSTOM_DAQPRJ: damaged})
    assert result["type"] is FlowResultType.MENU
    preview = result["description_placeholders"]["preview"]
    assert "- Flow heating circuit 3: 44.8 °C" in preview
    assert "- 3 values are not described by the boiler itself" in preview

    # The fitted definition can be corrected by hand.
    result = await hass.config_entries.flow.async_configure(result["flow_id"], {"next_step_id": "custom"})
    assert result["type"] is FlowResultType.FORM
    (field,) = result["data_schema"].schema
    fitted = field.description["suggested_value"]
    assert 'name="unused 60"' in fitted
    assert "Störungs Nr" in fitted
    edited = fitted.replace('name="unused 60"', 'name="Programm HKM1"')
    result = await hass.config_entries.flow.async_configure(result["flow_id"], {CONF_CUSTOM_DAQPRJ: edited})
    assert "not described" not in result["description_placeholders"]["preview"]

    result = await hass.config_entries.flow.async_configure(result["flow_id"], {"next_step_id": "finish"})
    assert result["type"] is FlowResultType.CREATE_ENTRY
    assert result["data"][CONF_CUSTOM_DAQPRJ] == edited
    assert result["data"][CONF_DIGITAL_WORDS] == 8
    await hass.async_block_till_done()
    assert result["result"].state is ConfigEntryState.LOADED
    assert hass.states.get("sensor.heizung_heating_circuit_3_flow_temperature").state == "44.8"
    assert hass.states.get("binary_sensor.heizung_heating_circuit_3_pump").state == "on"


async def test_custom_nano4_definition_to_builtin(hass: HomeAssistant, boiler: FakeBoiler) -> None:
    """An entry with a definition completed by hand keeps working and can change to the built-in layout."""
    boiler.values = NANO4_VALUES
    by_hand = NANO4_COMPLETE.replace('name="dummy', 'name="Reserve')
    entry = MockConfigEntry(
        domain=DOMAIN,
        title="Heizung",
        unique_id=f"{HOST}:{PORT}",
        data={
            CONF_HOST: HOST,
            CONF_PORT: PORT,
            CONF_LAYOUT: LAYOUT_CUSTOM,
            CONF_CUSTOM_DAQPRJ: by_hand,
            CONF_DIGITAL_WORDS: 8,
        },
    )
    await setup_entry(hass, entry)
    assert entry.state is ConfigEntryState.LOADED
    registry = er.async_get(hass)
    before = {item.unique_id: item.entity_id for item in er.async_entries_for_config_entry(registry, entry.entry_id)}

    result = await entry.start_reconfigure_flow(hass)
    result = await hass.config_entries.flow.async_configure(result["flow_id"], {CONF_HOST: HOST, CONF_PORT: PORT})
    assert result["description_placeholders"]["layout"] == "Nano.4, V14.1HAR.q (177 values)"
    # The definition in use is offered for editing.
    result = await hass.config_entries.flow.async_configure(result["flow_id"], {"next_step_id": "custom"})
    (field,) = result["data_schema"].schema
    assert field.description["suggested_value"] == by_hand
    hass.config_entries.flow.async_abort(result["flow_id"])

    result = await entry.start_reconfigure_flow(hass)
    result = await hass.config_entries.flow.async_configure(result["flow_id"], {CONF_HOST: HOST, CONF_PORT: PORT})
    result = await hass.config_entries.flow.async_configure(result["flow_id"], {"next_step_id": "finish"})
    assert result["reason"] == "reconfigure_successful"
    await hass.async_block_till_done()
    assert entry.data == {CONF_HOST: HOST, CONF_PORT: PORT, CONF_LAYOUT: "nano4_v14_1_q"}
    after = {item.unique_id: item.entity_id for item in er.async_entries_for_config_entry(registry, entry.entry_id)}
    assert after == before


async def test_reconfigure(hass: HomeAssistant, boiler: FakeBoiler, entry: MockConfigEntry) -> None:
    """A new address is stored, the layout detected again and the entry reloaded."""
    await setup_entry(hass, entry)
    result = await entry.start_reconfigure_flow(hass)
    assert result["type"] is FlowResultType.FORM
    assert result["step_id"] == "reconfigure"

    result = await hass.config_entries.flow.async_configure(
        result["flow_id"], {CONF_HOST: "192.0.2.11", CONF_PORT: 2323}
    )
    assert result["type"] is FlowResultType.MENU
    result = await hass.config_entries.flow.async_configure(result["flow_id"], {"next_step_id": "finish"})
    assert result["type"] is FlowResultType.ABORT
    assert result["reason"] == "reconfigure_successful"
    await hass.async_block_till_done()

    assert entry.data == {CONF_HOST: "192.0.2.11", CONF_PORT: 2323, CONF_LAYOUT: "nano2_124"}
    assert entry.unique_id == "192.0.2.11:2323"
    assert entry.title == "Hargassner"
    assert entry.state is ConfigEntryState.LOADED
    assert boiler.reads[-1] == ("192.0.2.11", 2323, 124)


async def test_reconfigure_to_custom_and_back(hass: HomeAssistant, boiler: FakeBoiler, entry: MockConfigEntry) -> None:
    """A stored custom definition is dropped when a built-in layout is chosen again."""
    await setup_entry(hass, entry)
    boiler.values = CUSTOM_VALUES
    result = await entry.start_reconfigure_flow(hass)
    result = await hass.config_entries.flow.async_configure(result["flow_id"], {CONF_HOST: HOST, CONF_PORT: PORT})
    assert result["step_id"] == "custom"
    result = await hass.config_entries.flow.async_configure(result["flow_id"], {CONF_CUSTOM_DAQPRJ: CUSTOM_DAQPRJ})
    result = await hass.config_entries.flow.async_configure(result["flow_id"], {"next_step_id": "finish"})
    assert result["reason"] == "reconfigure_successful"
    await hass.async_block_till_done()
    assert entry.data[CONF_LAYOUT] == LAYOUT_CUSTOM
    assert entry.state is ConfigEntryState.LOADED

    boiler.values = NANO2_VALUES
    result = await entry.start_reconfigure_flow(hass)
    result = await hass.config_entries.flow.async_configure(result["flow_id"], {CONF_HOST: HOST, CONF_PORT: PORT})
    result = await hass.config_entries.flow.async_configure(result["flow_id"], {"next_step_id": "finish"})
    assert result["reason"] == "reconfigure_successful"
    await hass.async_block_till_done()
    assert entry.data == {CONF_HOST: HOST, CONF_PORT: PORT, CONF_LAYOUT: "nano2_124"}


async def test_reconfigure_updates_address_in_old_title(hass: HomeAssistant, boiler: FakeBoiler) -> None:
    """Entries of version 1.x carry the address in their title."""
    entry = MockConfigEntry(
        domain=DOMAIN,
        title=f"Hargassner Nano ({HOST})",
        unique_id=f"{HOST}:{PORT}",
        data={CONF_HOST: HOST, CONF_PORT: PORT, CONF_LAYOUT: "nano2_124"},
    )
    await setup_entry(hass, entry)
    result = await entry.start_reconfigure_flow(hass)
    result = await hass.config_entries.flow.async_configure(
        result["flow_id"], {CONF_HOST: "192.0.2.11", CONF_PORT: PORT}
    )
    result = await hass.config_entries.flow.async_configure(result["flow_id"], {"next_step_id": "finish"})
    assert result["reason"] == "reconfigure_successful"
    assert entry.title == "Hargassner Nano (192.0.2.11)"


async def test_reconfigure_to_address_of_other_entry(
    hass: HomeAssistant, boiler: FakeBoiler, entry: MockConfigEntry
) -> None:
    """Two entries cannot point to the same boiler."""
    await setup_entry(hass, entry)
    MockConfigEntry(domain=DOMAIN, unique_id="192.0.2.11:23", data={CONF_HOST: "192.0.2.11"}).add_to_hass(hass)
    result = await entry.start_reconfigure_flow(hass)
    result = await hass.config_entries.flow.async_configure(result["flow_id"], {CONF_HOST: "192.0.2.11", CONF_PORT: 23})
    assert result["type"] is FlowResultType.ABORT
    assert result["reason"] == "already_configured"
    assert entry.data[CONF_HOST] == HOST


async def test_reconfigure_cannot_connect(hass: HomeAssistant, boiler: FakeBoiler, entry: MockConfigEntry) -> None:
    """The form is shown again with an error and the entry is not changed."""
    await setup_entry(hass, entry)
    boiler.error = CannotConnect("refused")
    result = await entry.start_reconfigure_flow(hass)
    result = await hass.config_entries.flow.async_configure(
        result["flow_id"], {CONF_HOST: "192.0.2.11", CONF_PORT: PORT}
    )
    assert result["type"] is FlowResultType.FORM
    assert result["errors"] == {"base": "cannot_connect"}
    assert entry.data[CONF_HOST] == HOST


async def test_options_flow(hass: HomeAssistant, boiler: FakeBoiler, entry: MockConfigEntry) -> None:
    """Changed options are stored and take effect after the reload."""
    await setup_entry(hass, entry)
    result = await hass.config_entries.options.async_init(entry.entry_id)
    assert result["type"] is FlowResultType.FORM
    assert result["step_id"] == "init"

    result = await hass.config_entries.options.async_configure(
        result["flow_id"], {CONF_SCAN_INTERVAL: 30, CONF_PELLET_ENERGY: 5.0, CONF_RAW_CHANNELS: True}
    )
    assert result["type"] is FlowResultType.CREATE_ENTRY
    await hass.async_block_till_done()
    assert entry.options == {CONF_SCAN_INTERVAL: 30, CONF_PELLET_ENERGY: 5.0, CONF_RAW_CHANNELS: True}
    assert entry.state is ConfigEntryState.LOADED
    assert entry.runtime_data.update_interval.total_seconds() == 30


async def test_options_flow_rejects_out_of_range(
    hass: HomeAssistant, boiler: FakeBoiler, entry: MockConfigEntry
) -> None:
    """The update interval must be between 10 and 3600 seconds."""
    await setup_entry(hass, entry)
    result = await hass.config_entries.options.async_init(entry.entry_id)
    with pytest.raises(InvalidData):
        await hass.config_entries.options.async_configure(
            result["flow_id"], {CONF_SCAN_INTERVAL: 5, CONF_PELLET_ENERGY: 4.8, CONF_RAW_CHANNELS: False}
        )
