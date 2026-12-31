---
id: UI_Treasury
type: ui
category: Hud
status: Draft
---

# Treasury

> **Flow:** [_UI_Flow](../_UI_Flow.md) · **Technical:** [_UI_Module › Treasury](../../../Technical_Design/UI/_UI_Module.md#treasury)

## Purpose

Shows in the top right corner what the team has earned, so that everybody sees a payment arrive.

## Elements

| Element | Type | Shows | Data source |
| --- | --- | --- | --- |
| `Gold_Value` | Value, with a label | The gold of the team | [M_Currencies](../../02_Systems/Progression/M_Currencies.md) |
| `Reputation_Value` | Value, with a label | The reputation of the team | [M_Currencies](../../02_Systems/Progression/M_Currencies.md) |

The backpack hint stands left of it ([UI_Hud_Hints](UI_Hud_Hints.md)).

## Input & Navigation

Display only.

## Used By

- [M_Currencies](../../02_Systems/Progression/M_Currencies.md), [F01_Commissions](../../01_Features/F01_Commissions.md)

## Waits for Later Steps

- **Numbers that count up:** with the art style of the interface.
