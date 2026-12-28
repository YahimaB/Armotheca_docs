---
id: UI_Door_Forecast
type: ui
category: World
status: Draft
---

# Door Forecast

> **Flow:** [_UI_Flow](../_UI_Flow.md) · **Technical:** [_UI_Module › Door Forecast](../../../Technical_Design/UI/_UI_Module.md#door-forecast)

## Purpose

Shows on a Magic Door what the horde behind it is hardened against and weak to, so the team can choose its weapons before it goes in.

## Elements

| Element | Type | Shows | Data source |
| --- | --- | --- | --- |
| Hardened | Two Labels with a shield, left on the door's frame | One Element and one Action | [M_Horde_Forecast](../../02_Systems/Exploration/M_Horde_Forecast.md) |
| Weak | Two Labels with a broken shield, right on the frame | One Element and one Action | [M_Horde_Forecast](../../02_Systems/Exploration/M_Horde_Forecast.md) |
| Turns in | Pips under the arch | How many expeditions the forecast still holds | [M_Horde_Forecast](../../02_Systems/Exploration/M_Horde_Forecast.md) |
| Fit | A small mark at each Label | Lit if a weapon in this player's slots carries that treatment | [M_Weapon_Modifiers](../../02_Systems/Crafting/M_Weapon_Modifiers.md) |

## States

| State | Look |
| --- | --- |
| Door not owned | Not shown |
| Owned | Shown in every state of the door, also while an expedition is inside |
| The forecast has turned | The four names change with a flash, and a message goes to everyone, wherever they are |

## Input & Navigation

Display only. Readable from the middle of the hall; elements by colour and by name.

## Used By

- [M_Horde_Forecast](../../02_Systems/Exploration/M_Horde_Forecast.md), [E_Magic_Door](../../03_Entities/Props/Interactive/E_Magic_Door/E_Magic_Door.md)
