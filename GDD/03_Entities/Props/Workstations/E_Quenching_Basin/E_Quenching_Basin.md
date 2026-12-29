---
id: E_Quenching_Basin
type: entity
category: Props
status: Cut
---

# Quenching Basin

> **Roster:** [_Prop_List](../../_Prop_List.md) · **Technical:** [_Processing_Module › Technical Specifications](../../../../../Technical_Design/Processing/_Processing_Module.md#technical-specifications)

**Cut on 2026-12-27.** The stations of the technology tree replace it ([_Prop_List › Stations of the Technology Tree](../../_Prop_List.md#stations-of-the-technology-tree)); the closest is the Quenching Font. The doc is kept for the white-block build, which still has this station ([Implementation Status](../../../../../Development_Phases/Implementation_Status.md)).

## Description & Role

A basin that locks a blade in.

## Behaviour & States

- **Input → output:** Unquenched blade → Blade
- Unlock tier: [M_Workshop_Tiers](../../../../02_Systems/Progression/M_Workshop_Tiers.md).

## Mechanics

- [M_Material_Processing](../../../../02_Systems/Processing/M_Material_Processing.md): quenching.
- [M_Instant_Interaction](../../../../02_Systems/Interaction/M_Instant_Interaction.md): plunging the blade.

## UI

[UI_Interaction_Prompt](../../../../05_UI/Hud/UI_Interaction_Prompt.md)

## Art & Audio References

- Look: [L00_Props › Workstations](../../../../../Art_Direction/02_Locations/L00_Workshop/L00_Props.md#workstations).

## Appears In

- [L00_Workshop](../../../../04_Locations/L00_Workshop/L00_Workshop.md)
- [F02_Weapon_Crafting](../../../../01_Features/F02_Weapon_Crafting.md)
