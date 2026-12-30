---
id: UI_Player_Name
type: ui
category: World
status: Draft
---

# Player Name

> **Flow:** [_UI_Flow](../_UI_Flow.md) · **Technical:** [_UI_Module › Player Name](../../../Technical_Design/UI/_UI_Module.md#player-name)

## Purpose

Tells teammates apart in the world: above every other player's character stands their name in their colour.

## Elements

| Element | Type | Shows | Data source |
| --- | --- | --- | --- |
| `PlayerName_Marker` | Marker | The player's name, in their player colour. It always faces the viewer | [F07_Co_Op › The Session](../../01_Features/F07_Co_Op.md#the-session) |

## States

- **The own character has no marker:** a player knows who they are.

## Used By

- [E_Player](../../03_Entities/Player/E_Player/E_Player.md), [F07_Co_Op](../../01_Features/F07_Co_Op.md)

## Waits for Later Steps

- **The player colour on the character itself:** when the owner of the game ends the white-block phase.
