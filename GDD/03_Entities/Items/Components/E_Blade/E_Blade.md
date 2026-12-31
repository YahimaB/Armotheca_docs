---
id: E_Blade
type: entity
category: Items
status: Draft
---

# Blade

> **Roster:** [_Item_List](../../_Item_List.md#components) · **Technical:** [_Crafting_Module › Parts](../../../../../Technical_Design/Crafting/_Crafting_Module.md#parts)

## Description & Role

The payload of a sword ([M_Assembly](../../../../02_Systems/Crafting/M_Assembly.md)). Its metal sets the Base Damage of the sword ([M_Quality › Stocks](../../../../02_Systems/Crafting/M_Quality.md#stocks)).

## Mechanics

- **Made** at the Rune Anvil, from a Hot blade metal ([_Item_List › Components](../../_Item_List.md#components)).
- **Its Quality** comes from the strikes of the player who makes it ([M_Processing_Mini_Game](../../../../02_Systems/Processing/M_Processing_Mini_Game.md)).
- **It carries up to two modifiers,** worked in at the same station ([M_Weapon_Modifiers](../../../../02_Systems/Crafting/M_Weapon_Modifiers.md)).

## UI

- [UI_Backpack](../../../../05_UI/Screens/UI_Backpack.md): its stock, its Quality and its modifiers.
- [UI_Assembly_Bench](../../../../05_UI/Screens/UI_Assembly_Bench.md): the slot it goes into.

## Art & Audio References

- Look: [Items › Weapon Components](../../../../../Art_Direction/01_Shared/Items.md#weapon-components).

## Appears In

- [F02_Weapon_Crafting](../../../../01_Features/F02_Weapon_Crafting.md)
