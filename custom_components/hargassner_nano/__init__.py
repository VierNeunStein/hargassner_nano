"""Hargassner boilers with touch control, read through their telnet port."""

from __future__ import annotations

from functools import partial
import logging
from pathlib import Path

from homeassistant.components.frontend import add_extra_js_url
from homeassistant.components.http import StaticPathConfig
from homeassistant.const import CONF_HOST, CONF_PORT, CONF_SCAN_INTERVAL, Platform
from homeassistant.core import HomeAssistant, callback
from homeassistant.exceptions import ConfigEntryError, ConfigEntryNotReady
from homeassistant.helpers import config_validation as cv, entity_registry as er, issue_registry as ir
from homeassistant.helpers.typing import ConfigType
from homeassistant.loader import async_get_integration

from .client import HargassnerError, async_is_public_address, async_read_telegram
from .const import (
    CONF_CUSTOM_DAQPRJ,
    CONF_DIGITAL_WORDS,
    CONF_LAYOUT,
    CONF_RAW_CHANNELS,
    CUSTOM_LAYOUT_TITLE,
    DEFAULT_PORT,
    DEFAULT_SCAN_INTERVAL,
    DOMAIN,
    FRONTEND_FILE,
    FRONTEND_URL,
    LAYOUT_AUTO,
    LAYOUT_CUSTOM,
)
from .coordinator import HargassnerConfigEntry, HargassnerCoordinator, address_issue_id, layout_issue_id
from .layout import Layout, LayoutError, builtin_layouts, detect_layout, parse_daqprj
from .model import entity_keys, promoted_raw_keys

_LOGGER = logging.getLogger(__name__)

PLATFORMS: list[Platform] = [Platform.BINARY_SENSOR, Platform.SENSOR]

CONFIG_SCHEMA = cv.config_entry_only_config_schema(DOMAIN)


async def async_setup(hass: HomeAssistant, config: ConfigType) -> bool:
    """Serve the dashboard cards, once for all boilers."""
    await _async_register_frontend(hass)
    return True


async def async_setup_entry(hass: HomeAssistant, entry: HargassnerConfigEntry) -> bool:
    """Set up a boiler."""
    host: str = entry.data[CONF_HOST]
    port: int = entry.data.get(CONF_PORT, DEFAULT_PORT)
    await _async_check_address(hass, entry, host)
    layout = await _async_get_layout(hass, entry, host, port)
    # Entries created by version 1.x keep the interval in their data.
    scan_interval: int = entry.options.get(
        CONF_SCAN_INTERVAL, entry.data.get(CONF_SCAN_INTERVAL, DEFAULT_SCAN_INTERVAL)
    )

    coordinator = HargassnerCoordinator(hass, entry, layout, host, port, scan_interval)
    await coordinator.async_config_entry_first_refresh()
    entry.runtime_data = coordinator

    _async_keep_promoted_entities(hass, entry, layout)
    _async_remove_stale_entities(hass, entry, layout)
    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    # No update listener: the options flow and the reconfigure flow reload the entry
    # themselves. Home Assistant does not allow both.
    return True


async def async_unload_entry(hass: HomeAssistant, entry: HargassnerConfigEntry) -> bool:
    """Unload a boiler."""
    ir.async_delete_issue(hass, DOMAIN, layout_issue_id(entry.entry_id))
    ir.async_delete_issue(hass, DOMAIN, address_issue_id(entry.entry_id))
    return await hass.config_entries.async_unload_platforms(entry, PLATFORMS)


async def _async_register_frontend(hass: HomeAssistant) -> None:
    """Serve the cards and load them on every page, so nobody has to add a resource."""
    directory = Path(__file__).parent / "frontend"
    integration = await async_get_integration(hass, DOMAIN)

    def modified() -> int:
        return int((directory / FRONTEND_FILE).stat().st_mtime)

    # Version and time in the address: browsers fetch the file again after an update.
    stamp = await hass.async_add_executor_job(modified)
    await hass.http.async_register_static_paths([StaticPathConfig(FRONTEND_URL, str(directory), cache_headers=False)])
    add_extra_js_url(hass, f"{FRONTEND_URL}/{FRONTEND_FILE}?v={integration.version}-{stamp}")


async def _async_check_address(hass: HomeAssistant, entry: HargassnerConfigEntry, host: str) -> None:
    """Warn in the repairs if the boiler is reached through a public address.

    Its port 23 then is open to the internet, without a password. The entry still works.
    """
    issue_id = address_issue_id(entry.entry_id)
    if not await async_is_public_address(host):
        ir.async_delete_issue(hass, DOMAIN, issue_id)
        return
    ir.async_create_issue(
        hass,
        DOMAIN,
        issue_id,
        is_fixable=False,
        is_persistent=False,
        severity=ir.IssueSeverity.WARNING,
        translation_key="public_address",
        translation_placeholders={"name": entry.title, "host": host},
    )


async def _async_get_layout(hass: HomeAssistant, entry: HargassnerConfigEntry, host: str, port: int) -> Layout:
    """Return the layout the entry is configured for."""
    key: str = entry.data.get(CONF_LAYOUT, LAYOUT_AUTO)

    if key == LAYOUT_CUSTOM:
        try:
            return await hass.async_add_executor_job(
                partial(
                    parse_daqprj,
                    entry.data[CONF_CUSTOM_DAQPRJ],
                    key=LAYOUT_CUSTOM,
                    title=CUSTOM_LAYOUT_TITLE,
                    digital_words=entry.data.get(CONF_DIGITAL_WORDS),
                )
            )
        except (KeyError, LayoutError) as err:
            raise ConfigEntryError(
                f"The stored DAQPRJ definition is not usable ({err}). Reconfigure the integration."
            ) from err

    layouts = await hass.async_add_executor_job(builtin_layouts)
    if key != LAYOUT_AUTO:
        if key not in layouts:
            raise ConfigEntryError(f"Unknown layout '{key}'. Reconfigure the integration.")
        return layouts[key]

    # Entry created by version 1.x, which knew a single layout: find out which layout
    # the boiler uses and remember it.
    try:
        values = await async_read_telegram(host, port)
    except HargassnerError as err:
        raise ConfigEntryNotReady(str(err)) from err
    layout = detect_layout(values)
    if layout is None:
        raise ConfigEntryError(
            f"The boiler sends {len(values)} values per line, which does not identify a known layout. "
            "Reconfigure the integration to select the layout."
        )
    _LOGGER.info("Detected layout '%s' for %s", layout.title, entry.title)
    hass.config_entries.async_update_entry(entry, data={**entry.data, CONF_LAYOUT: layout.key})
    return layout


@callback
def _async_keep_promoted_entities(hass: HomeAssistant, entry: HargassnerConfigEntry, layout: Layout) -> None:
    """Let raw entities in use continue as the regular entity that replaces them.

    They keep their entity id and history. Raw entities nobody enabled are not worth it:
    they would stay disabled, while the regular entity is enabled if the part is installed.
    """
    registry = er.async_get(hass)
    prefix = f"{entry.entry_id}_"
    for platform, keys in zip((Platform.SENSOR, Platform.BINARY_SENSOR), promoted_raw_keys(layout), strict=True):
        for raw_key, key in keys.items():
            entity_id = registry.async_get_entity_id(platform, DOMAIN, prefix + raw_key)
            if entity_id is None or registry.async_get_entity_id(platform, DOMAIN, prefix + key) is not None:
                continue
            if registry.async_get(entity_id).disabled_by is not er.RegistryEntryDisabler.INTEGRATION:
                registry.async_update_entity(entity_id, new_unique_id=prefix + key)


@callback
def _async_remove_stale_entities(hass: HomeAssistant, entry: HargassnerConfigEntry, layout: Layout) -> None:
    """Remove entities that the current layout and options no longer provide."""
    valid = {
        f"{entry.entry_id}_{key}"
        for key in entity_keys(layout, raw_channels=entry.options.get(CONF_RAW_CHANNELS, False))
    }
    registry = er.async_get(hass)
    for reg_entry in er.async_entries_for_config_entry(registry, entry.entry_id):
        if reg_entry.unique_id not in valid:
            _LOGGER.info("Removing entity %s, which is no longer provided", reg_entry.entity_id)
            registry.async_remove(reg_entry.entity_id)
