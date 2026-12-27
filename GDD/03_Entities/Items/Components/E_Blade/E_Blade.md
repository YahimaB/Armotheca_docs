---
id: E_Blade
type: entity
category: Items
status: Draft
---

# Blade

> **Roster:** [_Item_List](../../_Item_List.md) · **Technical:** [_Crafting_Module › Architecture](../../../../../Technical_Design/Crafting/_Crafting_Module.md#architecture--implementation-approaches)

## Description & Role

Payload for swords ([M_Assembly](../../../../02_Systems/Crafting/M_Assembly.md)).

## Mechanics

- Production: at the Rune Anvil, from a blade metal made Hot: iron, Cast Steel, Star-steel or a Layered Billet. The metal sets Base Damage ([M_Resource_Processing › Components](../../../../02_Systems/Processing/M_Resource_Processing.md#components)).
- Modifiers are worked into it at the same station ([M_Weapon_Modifiers](../../../../02_Systems/Crafting/M_Weapon_Modifiers.md)).
- Materials: [_Item_List › Materials](../../_Item_List.md#materials).
- Snapped into the [E_Assembly_Bench](../../../Props/Workstations/E_Assembly_Bench/E_Assembly_Bench.md).

## UI

[UI_Assembly_Bench](../../../../05_UI/World/UI_Assembly_Bench.md): socket display.

## Appears In

- [L00_Workshop](../../../../04_Locations/L00_Workshop/L00_Workshop.md)
- [F02_Weapon_Crafting](../../../../01_Features/F02_Weapon_Crafting.md)
