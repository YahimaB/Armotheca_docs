---
id: UI_Timing_Bar
type: ui
category: Hud
status: Draft
---

# Timing Bar

> **Flow:** [_UI_Flow](../_UI_Flow.md) · **Technical:** [_UI_Module › Timing Bar](../../../Technical_Design/UI/_UI_Module.md#timing-bar)

## Purpose

Shows a player who makes a component when to let go ([M_Processing_Mini_Game](../../02_Systems/Processing/M_Processing_Mini_Game.md)). It stands just under the middle of the screen, close to the hands of the character, and only for the player who strikes.

## Elements

| Element | Type | Shows | Data source |
| --- | --- | --- | --- |
| `Good_Zone`, `Perfect_Zone` | Two marked spans on the bar, the narrow one inside the wide one | Where letting go is a good and a perfect strike | [M_Processing_Mini_Game › What a Strike Gives](../../02_Systems/Processing/M_Processing_Mini_Game.md#what-a-strike-gives) |
| `Cursor` | A line that runs along the bar while the button is down | How far the hammer is up | [M_Processing_Mini_Game › A Strike](../../02_Systems/Processing/M_Processing_Mini_Game.md#a-strike) |
| `Strikes_Value` | Value over the bar | Which strike this is, of how many: `Strike 2 of 3` | The same |
| `Result_Value` | Value under the bar | The last strike: `Perfect`, `Good`, `Off-beat`. Nothing for a plain one | [M_Processing_Mini_Game › What a Strike Gives](../../02_Systems/Processing/M_Processing_Mini_Game.md#what-a-strike-gives) |

## States

- **Hidden** unless the player holds at a job that is struck. It stays for a moment after a strike, so that the result can be read.
- **The progress bar of the prompt** is hidden while this one shows: there is one bar at a time.

## Input & Navigation

Display only. The button is that of the hold.

## Used By

- [M_Processing_Mini_Game](../../02_Systems/Processing/M_Processing_Mini_Game.md)
