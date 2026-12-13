---
id: UI_Pinned_Letter
type: ui
category: Hud
status: Draft
---

# Pinned Letter

> **Flow:** [_UI_Flow](../_UI_Flow.md) · **Technical:** [_UI_Module › Letter Commission Board](../../../Technical_Design/UI/_UI_Module.md#letter-commission-board)

## Purpose

Shows the pinned letter in a corner of the HUD, so players at the forge or in realms can check requirements without returning to the board.

## Elements

| Element | Type | Shows | Data source |
| --- | --- | --- | --- |
| Pinned letter | Panel | Client in its faction colour, criteria, time left | [M_Commission_Criteria](../../02_Systems/Orders/M_Commission_Criteria.md), [_Client_Roster](../../03_Entities/NPCs/Clients/_Client_Roster.md) |

## Input & Navigation

- Each player pins one letter for themselves on the [UI_Letter_Commission_Board](../World/UI_Letter_Commission_Board.md); pinning another one replaces it.
- The same button unpins it.
- It disappears when the letter is delivered or expires.

## Used By

- [F01_Commissions](../../01_Features/F01_Commissions.md)
