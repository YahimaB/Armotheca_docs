---
id: UI_Rig_State
type: ui
category: World
status: Draft
---

# Rig State

> **Flow:** [_UI_Flow](../_UI_Flow.md) · **Technical:** [_UI_Module › Rig State](../../../Technical_Design/UI/_UI_Module.md#rig-state)

## Purpose

Shows how a planted rig fares: over the rig in the realm, and at the receiving basket for those at home.

## Elements

| Element | Type | Shows | Data source |
| --- | --- | --- | --- |
| Health | Bar over the rig | Health left | [M_Harvest_Rigs](../../02_Systems/Exploration/M_Harvest_Rigs.md) |
| Gathers | Label over the rig | The material, and a fill that runs to the next unit | [M_Harvest_Rigs](../../02_Systems/Exploration/M_Harvest_Rigs.md) |
| Sent home | Label over the rig and at the basket | How many units it has sent | [M_Harvest_Rigs](../../02_Systems/Exploration/M_Harvest_Rigs.md) |

## States

| State | Look |
| --- | --- |
| Untouched | Only the fill; the health bar is hidden |
| Under attack | The bar shows and flashes; on the realm's HUD an arrow at the edge of the screen points to the rig |
| Overrun | A message to everyone in the realm |

## Input & Navigation

Display only.

## Used By

- [M_Harvest_Rigs](../../02_Systems/Exploration/M_Harvest_Rigs.md)
