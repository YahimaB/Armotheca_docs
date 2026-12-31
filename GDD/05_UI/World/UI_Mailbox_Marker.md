---
id: UI_Mailbox_Marker
type: ui
category: World
status: Draft
---

# Mailbox Marker

> **Flow:** [_UI_Flow](../_UI_Flow.md) · **Technical:** [_UI_Module › Mailbox Marker](../../../Technical_Design/UI/_UI_Module.md#mailbox-marker)

## Purpose

Tells from afar where the mailbox is and whether letters wait there. It floats above the [E_Mailbox_Nexus](../../03_Entities/Props/Interactive/E_Mailbox_Nexus/E_Mailbox_Nexus.md) and always faces the viewer.

## Elements

| Element | Type | Shows | Data source |
| --- | --- | --- | --- |
| `Title` | Title | The name of the mailbox | [E_Mailbox_Nexus](../../03_Entities/Props/Interactive/E_Mailbox_Nexus/E_Mailbox_Nexus.md) |
| `Letters_Value` | Value | How many letters are on the board: `2 letters`, or `No letters` | [M_Letter_Flow › On the Board](../../02_Systems/Orders/M_Letter_Flow.md#on-the-board) |

## Used By

- [E_Mailbox_Nexus](../../03_Entities/Props/Interactive/E_Mailbox_Nexus/E_Mailbox_Nexus.md), [F01_Commissions](../../01_Features/F01_Commissions.md)
