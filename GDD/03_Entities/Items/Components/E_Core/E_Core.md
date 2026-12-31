---
id: E_Core
type: entity
category: Items
status: Draft
---

# Core

> **Roster:** [_Item_List](../../_Item_List.md#components) · **Technical:** [_Crafting_Module › Parts](../../../../../Technical_Design/Crafting/_Crafting_Module.md#parts)

## Description & Role

The payload of a wand or a staff ([M_Assembly](../../../../02_Systems/Crafting/M_Assembly.md)): an essence bound in a cage of wire. The essence sets the Base Damage of the weapon ([M_Quality › Stocks](../../../../02_Systems/Crafting/M_Quality.md#stocks)).

## Mechanics

- **Made** at the Spirit Stand, from an essence and Wire ([_Item_List › Components](../../_Item_List.md#components)).
- **Its stock, its Quality and its modifiers:** as every component has them ([M_Material_Processing › Components](../../../../02_Systems/Processing/M_Material_Processing.md#components)).

## UI

- [UI_Backpack](../../../../05_UI/Screens/UI_Backpack.md): its stock, its Quality and its modifiers.
- [UI_Assembly_Bench](../../../../05_UI/Screens/UI_Assembly_Bench.md): the slot it goes into.

## Art & Audio References

- Look: [Items › Weapon Components](../../../../../Art_Direction/01_Shared/Items.md#weapon-components).

## Appears In

- [F02_Weapon_Crafting](../../../../01_Features/F02_Weapon_Crafting.md)
