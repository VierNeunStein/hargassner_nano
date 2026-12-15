"""Repairs: detect the layout again after the boiler changed its data format."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

import voluptuous as vol

from homeassistant.components.repairs import RepairsFlow
from homeassistant.const import CONF_HOST, CONF_PORT

from .client import HargassnerError, async_read_telegram
from .const import CONF_CUSTOM_DAQPRJ, CONF_DIGITAL_WORDS, CONF_LAYOUT, DEFAULT_PORT
from .layout import Layout, detect_layout
from .texts import preview_lines

if TYPE_CHECKING:
    from homeassistant.config_entries import ConfigEntry
    from homeassistant.core import HomeAssistant
    from homeassistant.data_entry_flow import FlowResult


async def async_create_fix_flow(
    hass: HomeAssistant, issue_id: str, data: dict[str, str | int | float | None] | None
) -> RepairsFlow:
    """Create the flow that fixes a repair issue of this integration."""
    return LayoutRepairFlow(str((data or {}).get("entry_id", "")))


class LayoutRepairFlow(RepairsFlow):
    """Find the built-in layout that fits the boiler's new data format and switch to it.

    As during the setup, the user first sees a few decoded values to compare with the
    display, so a wrong layout is never taken over unseen. If no single built-in layout
    fits, the flow points to Reconfigure, where a layout can be chosen or the boiler's
    own description pasted.
    """

    def __init__(self, entry_id: str) -> None:
        """Initialize the flow for the config entry with the changed format."""
        self._entry_id = entry_id
        self._layout: Layout | None = None
        self._values: tuple[str, ...] = ()

    def _entry(self) -> ConfigEntry | None:
        return self.hass.config_entries.async_get_entry(self._entry_id)

    async def async_step_init(self, user_input: dict[str, Any] | None = None) -> FlowResult:
        """Read a line from the boiler and look for the layout that fits it."""
        if (entry := self._entry()) is None:
            return self.async_abort(reason="entry_removed")
        try:
            self._values = await async_read_telegram(entry.data[CONF_HOST], entry.data.get(CONF_PORT, DEFAULT_PORT))
        except HargassnerError:
            return self.async_abort(reason="cannot_connect")
        self._layout = await self.hass.async_add_executor_job(detect_layout, self._values)
        if self._layout is None:
            return self.async_abort(reason="no_layout", description_placeholders={"count": str(len(self._values))})
        return await self.async_step_confirm()

    async def async_step_confirm(self, user_input: dict[str, Any] | None = None) -> FlowResult:
        """Show some decoded values; on confirmation switch to the layout and reload."""
        assert self._layout is not None
        if (entry := self._entry()) is None:
            return self.async_abort(reason="entry_removed")
        if user_input is not None:
            # A custom definition of the old firmware is replaced by the built-in layout.
            data = {
                key: value for key, value in entry.data.items() if key not in (CONF_CUSTOM_DAQPRJ, CONF_DIGITAL_WORDS)
            }
            data[CONF_LAYOUT] = self._layout.key
            self.hass.config_entries.async_update_entry(entry, data=data)
            self.hass.config_entries.async_schedule_reload(entry.entry_id)
            return self.async_create_entry(data={})

        telegram = self._layout.decode(self._values)
        lines = preview_lines(self._layout, telegram, self.hass.config.language)
        return self.async_show_form(
            step_id="confirm",
            data_schema=vol.Schema({}),
            description_placeholders={
                "layout": self._layout.title,
                "count": str(len(self._values)),
                "preview": "\n".join(f"- {line}" for line in lines),
            },
        )
