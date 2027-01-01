---
id: UI_Messages
type: ui
category: Hud
status: Draft
---

# Messages

> **Flow:** [_UI_Flow](../_UI_Flow.md) · **Technical:** [_UI_Module › Messages](../../../Technical_Design/UI/_UI_Module.md#messages)

## Purpose

Tells every player in a short line what has just happened to the team, wherever they are. It never asks for an answer; what does is a notice ([UI_Notice](../Popups/UI_Notice.md)).

## Elements

| Element | Type | Shows | Data source |
| --- | --- | --- | --- |
| `Message_Toast` | Toast, near the top in the middle; a few, one below the other, the newest last | One message, in the colour of good or bad news | Below |

## The Messages

| What happened | Example | News |
| --- | --- | --- |
| A letter arrived | `New letter: Adventurers Guild` | Plain |
| A piece of a letter was taken | `City Garrison: piece 1 of 3 arrived` | Good |
| A letter was paid | `Adventurers Guild: +130 gold, +11 reputation` | Good |
| A weapon was rejected | `Arcane Academy rejects the weapon: −20 reputation` | Bad |
| A letter was missed | `City Garrison: letter missed, −8 reputation` | Bad |
| Somebody chose another research | `The team researches Pierce` | Plain |
| A weapon was given for it | `Pierce: +1 point (1 of 2)` | Good |
| A research is done | `Researched: Pierce` | Good |
| New goods came | `The Void Merchant has new goods` or `The Void Merchant has new goods, some of them cheaper` | Plain |
| Something was bought, or the free bundle taken | `Mira bought 3 Iron Ore for 36 gold`, `Mira took the free bundle` | Plain |
| The backpacks have grown | `Every backpack has 20 slots now` | Good |
| The last save was damaged, and the workshop goes on from the one before. Only the host is told | `The last save was damaged. This is the one before.` | Bad |
| A part of the saved workshop cannot be read, and nothing is saved this time. Only the host is told | `Part of this workshop could not be read. It is not saved this time.` | Bad |
| The workshop cannot be saved. Only the host is told | `The workshop could not be saved` | Bad |
| Powder beside a fire begins to give way ([M_Station_Building › Neighbours](../../02_Systems/Building/M_Station_Building.md#neighbours)) | `Blasting Powder beside a fire: Bin` | Bad |
| The host did not build or move what this player set down. Only this player is told | `Not built: No room` | Bad |
| The host did not lay the line of this player's helper. Only this player is told | `Line not laid: Something is in the way` | Bad |

The reputation stands there only where some is lost. What each means: [M_Letter_Flow](../../02_Systems/Orders/M_Letter_Flow.md), [M_Research](../../02_Systems/Progression/M_Research.md), [M_Void_Merchant](../../02_Systems/Progression/M_Void_Merchant.md), [M_Workshop_Save](../../02_Systems/Progression/M_Workshop_Save.md).

## States

- **A message goes by itself** after a few seconds.
- **When there are too many,** the oldest goes first.
- **It lies over an open screen,** so that a player at the letter board or in the backpack sees it too.

## Input & Navigation

Display only.

## Used By

- [M_Letter_Flow](../../02_Systems/Orders/M_Letter_Flow.md), [M_Currencies](../../02_Systems/Progression/M_Currencies.md), [M_Research](../../02_Systems/Progression/M_Research.md), [M_Void_Merchant](../../02_Systems/Progression/M_Void_Merchant.md), [M_Workshop_Save](../../02_Systems/Progression/M_Workshop_Save.md), [M_Station_Building](../../02_Systems/Building/M_Station_Building.md), [M_Material_Transport](../../02_Systems/Transport/M_Material_Transport.md)
