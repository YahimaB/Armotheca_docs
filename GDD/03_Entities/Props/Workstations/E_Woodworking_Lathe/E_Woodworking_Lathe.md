---
id: E_Woodworking_Lathe
type: entity
category: Props
status: Cut
---

# Woodworking Lathe

> **Roster:** [_Prop_List](../../_Prop_List.md) · **Technical:** [_Processing_Module › Technical Specifications](../../../../../Technical_Design/Processing/_Processing_Module.md#technical-specifications)

**Cut on 2026-12-27.** The stations of the technology tree replace it ([_Prop_List › Stations of the Technology Tree](../../_Prop_List.md#stations-of-the-technology-tree)); the closest is the Carving Spindle. The doc is kept for the white-block build, which still has this station ([Implementation Status](../../../../../Development_Phases/Implementation_Status.md)).

## Description & Role

Turns arcane lumber into the rough shape of a foundation.

## Behaviour & States

- **Input → output:** Arcane timber → rough Hilt, Short Shaft or Long Shaft
- Unlock tier: [M_Workshop_Tiers](../../../../02_Systems/Progression/M_Workshop_Tiers.md).

## Mechanics

- [M_Resource_Processing](../../../../02_Systems/Processing/M_Resource_Processing.md): selection and rough cut.
- [M_Continuous_Interaction](../../../../02_Systems/Interaction/M_Continuous_Interaction.md): holding the chisel.

## UI

[UI_Interaction_Prompt](../../../../05_UI/Hud/UI_Interaction_Prompt.md)

## Art & Audio References

- Look: [L00_Props › Workstations](../../../../../Art_Direction/02_Locations/L00_Workshop/L00_Props.md#workstations).

## Appears In

- [L00_Workshop](../../../../04_Locations/L00_Workshop/L00_Workshop.md)
- [F02_Weapon_Crafting](../../../../01_Features/F02_Weapon_Crafting.md)
