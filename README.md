# Hello Occupancy

This repository was made by `uvx ha-harness scaffold` (the `occupancy` start,
all the defaults). It is a **template repository**: click *Use this template*,
rename the domain, and replace the rule in `binary_sensor.py`.

A Home Assistant custom integration, set up to be developed with
[ha-harness](https://haharness.dev): a lived-in simulated house, real Home
Assistant, and a score for what your integration does in it.

## Try it

From this directory, with [uv](https://docs.astral.sh/uv/) installed (nothing
else to download):

```bash
uvx ha-harness new --name demo --days 2     # build a house, start Home Assistant
uvx ha-harness score --name demo             # grade it against what really happened
uvx ha-harness tui                            # a dashboard over it all
uvx ha-harness destroy --name demo
```

The harness finds your integration in `custom_components/hello_occupancy` and your
plugin in `harness_plugin.py` (named in `pyproject.toml`). Edit the integration,
restart the instance, and see what changed.

## What is here

| Path | What it is |
| --- | --- |
| `custom_components/hello_occupancy/` | The integration. Search for `TODO`. |
| `harness_plugin.py` | Tells the harness how to set the integration up for a house. |
| `pyproject.toml` | Registers the plugin and makes it the default. |
| `tests/` | Tests that the plugin seeds a valid entry for every house. |
| `.github/workflows/harness.yml` | Runs the harness on every push. |
| `hacs.json` | Makes it installable through HACS. |

## Install

Add this repository to [HACS](https://hacs.xyz) as a custom repository (type: Integration), or copy `custom_components/hello_occupancy` into your Home Assistant `custom_components` folder.
