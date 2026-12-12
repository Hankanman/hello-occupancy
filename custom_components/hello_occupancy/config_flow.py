"""Config flow for Hello Occupancy.

The harness seeds the config entry itself (see ``harness_plugin.py``), so this
is only what a person sees when they add the integration by hand.
"""

from __future__ import annotations

from typing import Any

from homeassistant.config_entries import ConfigFlow, ConfigFlowResult

from .const import DOMAIN


class HelloOccupancyConfigFlow(ConfigFlow, domain=DOMAIN):
    """Add Hello Occupancy, once."""

    VERSION = 1

    async def async_step_user(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        """Create the entry. TODO: ask for what your integration needs here."""
        await self.async_set_unique_id(DOMAIN)
        self._abort_if_unique_id_configured()
        return self.async_create_entry(title="Hello Occupancy", data={"areas": {}})

