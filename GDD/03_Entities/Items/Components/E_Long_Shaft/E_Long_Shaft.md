---
id: E_Long_Shaft
type: entity
category: Items
status: Draft
---

# Long Shaft

> **Roster:** [_Item_List](../../_Item_List.md#components) · **Technical:** [_Crafting_Module › Parts](../../../../../Technical_Design/Crafting/_Crafting_Module.md#parts)

## Description & Role

The foundation of a staff ([M_Assembly](../../../../02_Systems/Crafting/M_Assembly.md)). Its timber sets how long the treatments of the staff last ([M_Quality › Stocks](../../../../02_Systems/Crafting/M_Quality.md#stocks)).

## Mechanics

- **Made** at the Carving Spindle, from a Turned Shaft of any timber ([_Item_List › Components](../../_Item_List.md#components)).
- **Its stock, its Quality and its modifiers:** as every component has them ([M_Material_Processing › Components](../../../../02_Systems/Processing/M_Material_Processing.md#components)).

## UI

- [UI_Backpack](../../../../05_UI/Screens/UI_Backpack.md): its stock, its Quality and its modifiers.
- [UI_Assembly_Bench](../../../../05_UI/Screens/UI_Assembly_Bench.md): the slot it goes into.

## Art & Audio References

- Look: [Items › Weapon Components](../../../../../Art_Direction/01_Shared/Items.md#weapon-components).

## Appears In

- [F02_Weapon_Crafting](../../../../01_Features/F02_Weapon_Crafting.md)
