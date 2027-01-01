---
id: UI_Station_Marker
type: ui
category: World
status: Draft
---

# Station Marker

> **Flow:** [_UI_Flow](../_UI_Flow.md) · **Technical:** [_UI_Module › Station Marker](../../../Technical_Design/UI/_UI_Module.md#station-marker)

## Purpose

Tells from afar what a station does and, if it stands still, why. It floats above every station and above the assembly bench, and always faces the viewer.

## Elements

| Element | Type | Shows | Data source |
| --- | --- | --- | --- |
| `Title` | Title | The name of the station | [_Prop_List › Stations](../../03_Entities/Props/_Prop_List.md#stations) |
| `Work_Value` | Value | What it is set to make: `Makes Flux`, or `Works in a modifier`, and once the material lies there `Works in Burn`. At the assembly bench the weapon that the parts on it make: `Makes Star-steel Ebony Sword`; nothing while a part is missing, because nobody sets the bench | [M_Material_Processing › One Work at a Time](../../02_Systems/Processing/M_Material_Processing.md#one-work-at-a-time) |
| `State_Value` | Value | Why it stands still: `Take the product first`, `Leftover tray full`, `Fire is out`, `Needs Slag + Obsidian`, `Carries two others`, `Carries it already`, or `Ready` where it wants hands and no imp sits there. Nothing while it works. The assembly bench names what is missing: `Needs a foundation and a payload`, or with a Core on it `Needs Short Shaft / Long Shaft` | [M_Material_Processing › A Job](../../02_Systems/Processing/M_Material_Processing.md#a-job) |
| `Progress_Bar` | Bar | How far the job is | The same |

## States

- **Works:** the bar shows, also while the progress of a hold is only kept. For a component it is the share of the strikes that are done.
- **Stands still:** no bar, and the reason. Where several hold: [_Processing_System › When Something Stops](../../02_Systems/Processing/_Processing_System.md#when-something-stops).

## Used By

- [M_Material_Processing](../../02_Systems/Processing/M_Material_Processing.md)
