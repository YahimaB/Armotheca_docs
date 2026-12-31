---
id: E_Staff
type: entity
category: Items
status: Draft
---

# Staff

> **Roster:** [_Item_List](../../_Item_List.md) · **Technical:** [_Crafting_Module › Joining](../../../../../Technical_Design/Crafting/_Crafting_Module.md#joining)

## Description & Role

A two-handed weapon, joined from a [Long Shaft](../../Components/E_Long_Shaft/E_Long_Shaft.md) (foundation) and a [Core](../../Components/E_Core/E_Core.md) (payload) at the assembly bench ([M_Assembly](../../../../02_Systems/Crafting/M_Assembly.md)).

## Stats

Quality and Base Damage only ([M_Quality](../../../../02_Systems/Crafting/M_Quality.md)). It carries up to four modifiers, one of each group ([M_Weapon_Modifiers](../../../../02_Systems/Crafting/M_Weapon_Modifiers.md)).

## Mechanics

- **Its name** follows from what it is made of ([M_Weapon_Naming](../../../../02_Systems/Crafting/M_Weapon_Naming.md)).
- **It lies in the backpack or in its weapon slot** ([M_Inventory_Player › Weapon Slots](../../../../02_Systems/Inventory/M_Inventory_Player.md#weapon-slots)).

## UI

- [UI_Assembly_Bench](../../../../05_UI/Screens/UI_Assembly_Bench.md): the weapon before it is made.
- [UI_Backpack](../../../../05_UI/Screens/UI_Backpack.md), [UI_Weapon_Slots](../../../../05_UI/Hud/UI_Weapon_Slots.md)

## Appears In

- [F02_Weapon_Crafting](../../../../01_Features/F02_Weapon_Crafting.md)

## Waits for Later Steps

- **Its attack:** [M_Magic_Orb](../../../../02_Systems/Combat/M_Magic_Orb.md), a slow orb that passes through every enemy in its line, by itself from its weapon slot ([M_Auto_Attack](../../../../02_Systems/Combat/M_Auto_Attack.md)). With Combat.
- **Delivering it to a client:** with Orders.
