---
id: E_Short_Shaft
type: entity
category: Items
status: Draft
---

# Short Shaft

> **Roster:** [_Item_List](../../_Item_List.md#components) · **Technical:** [_Crafting_Module › Parts](../../../../../Technical_Design/Crafting/_Crafting_Module.md#parts)

## Description & Role

The foundation of a wand ([M_Assembly](../../../../02_Systems/Crafting/M_Assembly.md)). Its timber sets how long the treatments of the wand last ([M_Quality › Stocks](../../../../02_Systems/Crafting/M_Quality.md#stocks)).

## Mechanics

- **Made** at the Carving Spindle, from a Turned Shaft of any timber ([_Item_List › Components](../../_Item_List.md#components)).
- **Its Quality** comes from the strikes of the player who makes it ([M_Processing_Mini_Game](../../../../02_Systems/Processing/M_Processing_Mini_Game.md)).
- **It carries up to two modifiers,** worked in at the same station ([M_Weapon_Modifiers](../../../../02_Systems/Crafting/M_Weapon_Modifiers.md)).

## UI

- [UI_Backpack](../../../../05_UI/Screens/UI_Backpack.md): its stock, its Quality and its modifiers.
- [UI_Assembly_Bench](../../../../05_UI/Screens/UI_Assembly_Bench.md): the slot it goes into.

## Art & Audio References

- Look: [Items › Weapon Components](../../../../../Art_Direction/01_Shared/Items.md#weapon-components).

## Appears In

- [F02_Weapon_Crafting](../../../../01_Features/F02_Weapon_Crafting.md)
