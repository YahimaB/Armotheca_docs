---
id: E_Aether_Chute
type: entity
category: Props
status: Draft
---

# Aether Drop-Chute

> **Roster:** [_Prop_List](../../_Prop_List.md) · **Technical:** [Door_Instances](../../../../../Technical_Design/Exploration/Door_Instances.md)

## Description & Role

A chute near the realm entry point that sends deposited items to a receiving basket in the workshop after a short delay ([Exploration › Doors](../../../../06_Balancing/Exploration.md#doors)). With entry sealed after the window, it is the main way to supply the workshop mid-run without ending anyone's expedition ([_Exploration_System](../../../../02_Systems/Exploration/_Exploration_System.md)).

## Behaviour & States

- Players empty their backpack into it, one item per press or all at once with a hold ([M_Inventory_Player › Taking and Putting](../../../../02_Systems/Inventory/M_Inventory_Player.md#taking-and-putting)).

## Mechanics

- [M_Instant_Interaction](../../../../02_Systems/Interaction/M_Instant_Interaction.md), [M_Continuous_Interaction](../../../../02_Systems/Interaction/M_Continuous_Interaction.md)

## UI

- [UI_Interaction_Prompt](../../../../05_UI/Hud/UI_Interaction_Prompt.md)

## Art & Audio References

- Look: [Realm Props › Aether Chute](../../../../../Art_Direction/01_Shared/Realm_Props.md#aether-chute).

## Appears In

- Entry area of every realm ([_World_Map](../../../../04_Locations/_World_Map.md)); the receiving basket is in [L00_Workshop](../../../../04_Locations/L00_Workshop/L00_Workshop.md).
- [F03_Expeditions](../../../../01_Features/F03_Expeditions.md)
