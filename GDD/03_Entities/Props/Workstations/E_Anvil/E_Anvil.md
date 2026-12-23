---
id: E_Anvil
type: entity
category: Props
status: Draft
---

# Anvil

> **Roster:** [_Prop_List](../../_Prop_List.md) · **Technical:** [_Processing_Module › Technical Specifications](../../../../../Technical_Design/Processing/_Processing_Module.md#technical-specifications)

## Description & Role

Shapes hot metal into a blade. One player at a time.

## Behaviour & States

- **Input → output:** Hot ingot → unquenched blade
- Unlock tier: [M_Workshop_Tiers](../../../../02_Systems/Progression/M_Workshop_Tiers.md).

## Mechanics

- [M_Resource_Processing](../../../../02_Systems/Processing/M_Resource_Processing.md): hammering.
- [M_Processing_Mini_Game](../../../../02_Systems/Processing/M_Processing_Mini_Game.md): the anvil strikes.

## UI

- [UI_Interaction_Prompt](../../../../05_UI/Hud/UI_Interaction_Prompt.md)
- Timing bar and gauge: [_UI_Flow › Built Without a Doc](../../../../05_UI/_UI_Flow.md#built-without-a-doc).

## Art & Audio References

- Look: [L00_Props › Workstations](../../../../../Art_Direction/02_Locations/L00_Workshop/L00_Props.md#workstations).

## Appears In

- [L00_Workshop](../../../../04_Locations/L00_Workshop/L00_Workshop.md)
- [F02_Weapon_Crafting](../../../../01_Features/F02_Weapon_Crafting.md)
