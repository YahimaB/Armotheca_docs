---
id: UI_Lectern_Marker
type: ui
category: World
status: Draft
---

# Lectern Marker

> **Flow:** [_UI_Flow](../_UI_Flow.md) · **Technical:** [_UI_Module › Technology Tree](../../../Technical_Design/UI/_UI_Module.md#technology-tree)

## Purpose

Tells from afar where the lectern is and what the team works for. It floats above the lectern of the Armoury ([M_Research › The Armoury](../../02_Systems/Progression/M_Research.md#the-armoury)) and always faces the viewer.

## Elements

| Element | Type | Shows | Data source |
| --- | --- | --- | --- |
| `Title` | Title | "Armoury" | |
| `Research_Value` | Value | The chosen research and its points: `Pierce 1/2`, or `Nothing chosen` | [M_Research › Choosing](../../02_Systems/Progression/M_Research.md#choosing) |

## Used By

- [M_Research](../../02_Systems/Progression/M_Research.md)
