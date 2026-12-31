---
id: UI_Pinned_Letter
type: ui
category: Hud
status: Draft
---

# Pinned Letter

> **Flow:** [_UI_Flow](../_UI_Flow.md) · **Technical:** [_UI_Module › Pinned Letter](../../../Technical_Design/UI/_UI_Module.md#pinned-letter)

## Purpose

Shows one letter on the HUD, so that a player at the forge can look up what is wanted without going back to the board.

## Elements

| Element | Type | Shows | Data source |
| --- | --- | --- | --- |
| `Title` | Title | The client, in its colour | [_Client_Roster](../../03_Entities/NPCs/Clients/_Client_Roster.md) |
| `Criteria_Value` | Value | Every criterion in a line of its own, with several pieces how many have arrived, as on the [board](../Screens/UI_Letter_Commission_Board.md#elements) | [M_Commission_Criteria](../../02_Systems/Orders/M_Commission_Criteria.md#the-criteria) |
| `Timer_Value` | Value | The time left, marked when the letter runs out | [M_Letter_Flow](../../02_Systems/Orders/M_Letter_Flow.md#on-the-board), [Orders › UI Thresholds](../../06_Balancing/Orders.md#ui-thresholds) |

It stands in the top right corner, below the [treasury](UI_Treasury.md).

## States

- **No letter is pinned:** nothing shows.
- **The pinned letter is gone,** because it was fulfilled or missed: it leaves the HUD. No other one takes its place.

## Input & Navigation

- **A player pins a letter on the [letter board](../Screens/UI_Letter_Commission_Board.md#input--navigation),** one at a time: pinning another replaces it.
- **Each player pins for themself.** Nobody else sees it.
- Display only here.

## Used By

- [F01_Commissions](../../01_Features/F01_Commissions.md), [M_Letter_Flow](../../02_Systems/Orders/M_Letter_Flow.md)
