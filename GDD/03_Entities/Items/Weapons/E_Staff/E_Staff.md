---
id: E_Staff
type: entity
category: Items
status: Draft
---

# Staff

> **Roster:** [_Item_List](../../_Item_List.md) · **Technical:** [_Crafting_Module › Architecture](../../../../../Technical_Design/Crafting/_Crafting_Module.md#architecture--implementation-approaches)

## Description & Role

2-handed weapon assembled from a **Long Shaft** (foundation) and a **Core** (payload) ([M_Assembly](../../../../02_Systems/Crafting/M_Assembly.md)). It is both a commission deliverable and a weapon players can equip.

## Stats

Quality and Base Damage only ([M_Quality](../../../../02_Systems/Crafting/M_Quality.md)). It carries up to four modifiers, one per group ([M_Weapon_Modifiers](../../../../02_Systems/Crafting/M_Weapon_Modifiers.md)).

## Mechanics

- Attack: [M_Magic_Orb](../../../../02_Systems/Combat/M_Magic_Orb.md), a slow orb that passes through every enemy in its line, by itself from a weapon slot ([M_Auto_Attack](../../../../02_Systems/Combat/M_Auto_Attack.md)), dealing Base Damage per hit, changed by the modifiers it carries ([M_Weapon_Modifiers](../../../../02_Systems/Crafting/M_Weapon_Modifiers.md)).
- Named by [M_Weapon_Naming](../../../../02_Systems/Crafting/M_Weapon_Naming.md).
- Carried in a weapon slot or the backpack ([M_Inventory_Player](../../../../02_Systems/Inventory/M_Inventory_Player.md)).

## UI

[UI_Assembly_Bench](../../../../05_UI/World/UI_Assembly_Bench.md): preview and output.

## Appears In

- [F02_Weapon_Crafting](../../../../01_Features/F02_Weapon_Crafting.md), [F04_Combat](../../../../01_Features/F04_Combat.md), [F01_Commissions](../../../../01_Features/F01_Commissions.md)
