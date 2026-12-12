"""Switch platform for Domolink Alarm."""
from __future__ import annotations

from typing import Any

from homeassistant.components.switch import SwitchEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.const import EntityCategory
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity import DeviceInfo
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from . import async_sync_sidebar_panel
from .const import (
    CONF_NAME,
    CONF_SHOW_SIDEBAR_PANEL,
    DEFAULT_NAME,
    DEFAULT_SHOW_SIDEBAR_PANEL,
    DOMAIN,
    VERSION,
)


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Set up the switch platform."""
    alarm_name = entry.options.get(CONF_NAME, entry.data.get(CONF_NAME, DEFAULT_NAME))
    async_add_entities([DomolinkAlarmSidebarSwitch(entry, alarm_name)])


class DomolinkAlarmSidebarSwitch(SwitchEntity):
    """Switch to show or hide the Domolink Alarm sidebar panel."""

    _attr_has_entity_name = True
    _attr_entity_category = EntityCategory.CONFIG
    _attr_icon = "mdi:dock-left"
    _attr_name = "Panneau Barre Latérale"

    def __init__(self, entry: ConfigEntry, alarm_name: str) -> None:
        """Initialize sidebar panel switch."""
        self._entry = entry
        self._attr_unique_id = f"domolink_sidebar_{entry.entry_id}"
        self._attr_device_info = DeviceInfo(
            identifiers={(DOMAIN, f"domolink_alarm_{entry.entry_id}")},
            name=alarm_name,
            manufacturer="Domolink",
            model="Domolink Smart Alarm",
            sw_version=VERSION,
        )

    @property
    def is_on(self) -> bool:
        """Return True if the sidebar panel is enabled."""
        return bool(
            self._entry.options.get(
                CONF_SHOW_SIDEBAR_PANEL,
                self._entry.data.get(CONF_SHOW_SIDEBAR_PANEL, DEFAULT_SHOW_SIDEBAR_PANEL),
            )
        )

    async def _async_set_sidebar(self, enabled: bool) -> None:
        new_options = {**self._entry.options, CONF_SHOW_SIDEBAR_PANEL: enabled}
        self.hass.config_entries.async_update_entry(self._entry, options=new_options)
        async_sync_sidebar_panel(self.hass, self._entry)
        self.async_write_ha_state()

    async def async_turn_on(self, **kwargs: Any) -> None:
        """Show the sidebar panel."""
        await self._async_set_sidebar(True)

    async def async_turn_off(self, **kwargs: Any) -> None:
        """Hide the sidebar panel."""
        await self._async_set_sidebar(False)
