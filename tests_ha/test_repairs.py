"""Tests of the repair that detects the layout again after the boiler changed its format."""

from __future__ import annotations

from typing import Any

from pytest_homeassistant_custom_component.common import MockConfigEntry

from custom_components.hargassner_nano.client import CannotConnect
from custom_components.hargassner_nano.const import (
    CONF_CUSTOM_DAQPRJ,
    CONF_DIGITAL_WORDS,
    CONF_LAYOUT,
    DOMAIN,
    LAYOUT_CUSTOM,
)
from custom_components.hargassner_nano.coordinator import layout_issue_id
from custom_components.hargassner_nano.layout import builtin_layouts
from custom_components.hargassner_nano.layout_data import BUILTIN_LAYOUTS
from homeassistant.components.repairs import repairs_flow_manager
from homeassistant.config_entries import ConfigEntryState
from homeassistant.const import CONF_HOST, CONF_PORT
from homeassistant.core import HomeAssistant
from homeassistant.data_entry_flow import FlowResultType
from homeassistant.helpers import issue_registry as ir
from homeassistant.setup import async_setup_component

from .conftest import HOST, PORT, TITLE, FakeBoiler, setup_entry

# A layout of another firmware: 120 values, while the recorded Nano.2 sends 124.
OLD_LAYOUT = "nano2_v14_1_q1"


def _entry(**data: Any) -> MockConfigEntry:
    return MockConfigEntry(
        domain=DOMAIN, title=TITLE, unique_id=f"{HOST}:{PORT}", data={CONF_HOST: HOST, CONF_PORT: PORT, **data}
    )


async def _setup_with_changed_format(hass: HomeAssistant, entry: MockConfigEntry) -> None:
    """Set up an entry whose layout no longer fits what the boiler sends."""
    assert await async_setup_component(hass, "repairs", {})
    await setup_entry(hass, entry)
    assert entry.state is ConfigEntryState.SETUP_RETRY
    issue = ir.async_get(hass).async_get_issue(DOMAIN, layout_issue_id(entry.entry_id))
    assert issue is not None
    assert issue.is_fixable
    assert issue.data == {"entry_id": entry.entry_id}


async def _open_repair(hass: HomeAssistant, entry: MockConfigEntry) -> dict[str, Any]:
    return await repairs_flow_manager(hass).async_init(DOMAIN, data={"issue_id": layout_issue_id(entry.entry_id)})


def _line_for(key: str) -> tuple[str, ...]:
    """Return a line that only the given built-in layout fits: zeros with the right decimals."""
    layout = builtin_layouts()[key]
    values = ["0"] * layout.value_count
    for channel in layout.analog:
        if channel.decimals:
            values[channel.index] = "0." + "0" * channel.decimals
    return tuple(values)


async def test_repair_while_entry_is_running(hass: HomeAssistant, boiler: FakeBoiler, entry: MockConfigEntry) -> None:
    """The usual case: a running entry gets a new format after a firmware update and is switched over."""
    assert await async_setup_component(hass, "repairs", {})
    await setup_entry(hass, entry)
    assert entry.state is ConfigEntryState.LOADED
    boiler.values = _line_for("nano_pk_v14_0_o3")
    await entry.runtime_data.async_refresh()
    await hass.async_block_till_done()
    assert ir.async_get(hass).async_get_issue(DOMAIN, layout_issue_id(entry.entry_id)) is not None

    result = await _open_repair(hass, entry)
    assert result["description_placeholders"]["layout"] == "Nano-PK, V14.0o3 (113 values)"
    result = await repairs_flow_manager(hass).async_configure(result["flow_id"], {})
    assert result["type"] is FlowResultType.CREATE_ENTRY
    await hass.async_block_till_done()

    assert entry.data[CONF_LAYOUT] == "nano_pk_v14_0_o3"
    assert entry.state is ConfigEntryState.LOADED
    assert entry.runtime_data.last_update_success
    assert ir.async_get(hass).async_get_issue(DOMAIN, layout_issue_id(entry.entry_id)) is None


async def test_repair_switches_to_detected_layout(hass: HomeAssistant, boiler: FakeBoiler) -> None:
    """The repair shows the values of the detected layout and switches to it on confirmation."""
    entry = _entry(**{CONF_LAYOUT: OLD_LAYOUT})
    await _setup_with_changed_format(hass, entry)

    result = await _open_repair(hass, entry)
    assert result["type"] is FlowResultType.FORM
    assert result["step_id"] == "confirm"
    placeholders = result["description_placeholders"]
    assert placeholders["layout"] == "Nano.2 (124 values)"
    assert placeholders["count"] == "124"
    assert "- Boiler temperature: 63.9 °C" in placeholders["preview"].splitlines()
    assert entry.data[CONF_LAYOUT] == OLD_LAYOUT  # nothing changes before the confirmation

    result = await repairs_flow_manager(hass).async_configure(result["flow_id"], {})
    assert result["type"] is FlowResultType.CREATE_ENTRY
    await hass.async_block_till_done()

    assert entry.data == {CONF_HOST: HOST, CONF_PORT: PORT, CONF_LAYOUT: "nano2_124"}
    assert entry.state is ConfigEntryState.LOADED
    assert ir.async_get(hass).async_get_issue(DOMAIN, layout_issue_id(entry.entry_id)) is None


async def test_repair_replaces_custom_definition(hass: HomeAssistant, boiler: FakeBoiler) -> None:
    """A pasted definition of the old firmware is replaced by the built-in layout that fits."""
    _, definition = BUILTIN_LAYOUTS[OLD_LAYOUT]
    entry = _entry(
        **{
            CONF_LAYOUT: LAYOUT_CUSTOM,
            CONF_CUSTOM_DAQPRJ: definition,
            CONF_DIGITAL_WORDS: builtin_layouts()[OLD_LAYOUT].digital_words,
        }
    )
    await _setup_with_changed_format(hass, entry)

    result = await _open_repair(hass, entry)
    result = await repairs_flow_manager(hass).async_configure(result["flow_id"], {})
    assert result["type"] is FlowResultType.CREATE_ENTRY
    await hass.async_block_till_done()

    assert entry.data == {CONF_HOST: HOST, CONF_PORT: PORT, CONF_LAYOUT: "nano2_124"}
    assert entry.state is ConfigEntryState.LOADED


async def test_repair_when_boiler_unreachable(hass: HomeAssistant, boiler: FakeBoiler) -> None:
    """Without an answer from the boiler the repair stops and the issue stays."""
    entry = _entry(**{CONF_LAYOUT: OLD_LAYOUT})
    await _setup_with_changed_format(hass, entry)
    boiler.error = CannotConnect("no answer")

    result = await _open_repair(hass, entry)
    assert result["type"] is FlowResultType.ABORT
    assert result["reason"] == "cannot_connect"
    assert entry.data[CONF_LAYOUT] == OLD_LAYOUT
    assert ir.async_get(hass).async_get_issue(DOMAIN, layout_issue_id(entry.entry_id)) is not None


async def test_repair_without_single_fitting_layout(hass: HomeAssistant, boiler: FakeBoiler) -> None:
    """If no built-in layout fits, the repair points to Reconfigure and changes nothing."""
    entry = _entry(**{CONF_LAYOUT: OLD_LAYOUT})
    await _setup_with_changed_format(hass, entry)
    boiler.values = ("1", "2", "3")

    result = await _open_repair(hass, entry)
    assert result["type"] is FlowResultType.ABORT
    assert result["reason"] == "no_layout"
    assert result["description_placeholders"] == {"count": "3"}
    assert entry.data[CONF_LAYOUT] == OLD_LAYOUT


async def test_repair_after_entry_was_removed(hass: HomeAssistant, boiler: FakeBoiler) -> None:
    """Confirming after the entry was deleted ends the repair without an error."""
    entry = _entry(**{CONF_LAYOUT: OLD_LAYOUT})
    await _setup_with_changed_format(hass, entry)
    result = await _open_repair(hass, entry)

    assert await hass.config_entries.async_remove(entry.entry_id)
    result = await repairs_flow_manager(hass).async_configure(result["flow_id"], {})
    assert result["type"] is FlowResultType.ABORT
    assert result["reason"] == "entry_removed"
