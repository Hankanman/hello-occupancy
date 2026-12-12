"""The harness plugin for Hello Occupancy.

Everything the harness needs to know about the integration. It is found through
``[tool.harness.plugins]`` in ``pyproject.toml``. See
https://haharness.dev/plugin-walkthrough/ for what each hook is for.
"""

from __future__ import annotations

from collections.abc import Mapping
from typing import Any

from harness import storage
from harness.plugins import BuildContext, Configured, Plugin
from harness.profiles import area_entities


class HelloOccupancy(Plugin):
    """Sets Hello Occupancy up for whichever house is being built."""

    name = "hello_occupancy"  # what --with calls it, and the key in pyproject.toml
    domain = "hello_occupancy"  # the directory under custom_components/
    title = "Hello Occupancy"
    github = "Hankanman/hello-occupancy"  # where its releases are published, for @latest and @<tag>

    def configure(self, context: BuildContext) -> Configured:
        """Seed the config entry, for this house, before Home Assistant starts."""
        assert context.profile is not None  # the household part gives us a house
        motion = {
            area.slug: area_entities(area).get("motion", [])
            for area in context.profile.areas
        }
        data = {"areas": {slug: ids for slug, ids in motion.items() if ids}}
        entry = storage.config_entry(self.domain, title=self.title, data=data)
        return Configured(entries=[entry], meta={"entry_id": entry["entry_id"]})

    def wait_until_ready(self, instance: Any, meta: Mapping[str, Any]) -> str:
        """Wait for the entry to load, and say how it went."""
        entry = instance.wait_for_config_entry(self.domain, meta.get("entry_id"))
        return f"config entry {entry.get('state')}"

    def occupancy_entity(self, area_slug: str) -> str | None:
        """The entity `harness score` grades for an area."""
        return f"binary_sensor.{area_slug}_hello_occupancy_occupied"


plugin = HelloOccupancy()
