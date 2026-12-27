---
id: E_Assembly_Bench
type: entity
category: Props
status: Draft
---

# Assembly Bench

> **Roster:** [_Prop_List](../../_Prop_List.md) · **Technical:** [_Crafting_Module › Architecture](../../../../../Technical_Design/Crafting/_Crafting_Module.md#architecture--implementation-approaches)

## Description & Role

The central work counter: a Foundation socket, a Payload socket and a lock mechanism struck with the Runed Mallet.

## Behaviour & States

- **Input → output:** Foundation + payload → weapon
- Unlock: not decided since the workshop tiers were cut ([M_Research](../../../../02_Systems/Progression/M_Research.md#what-the-workshop-tiers-gated)).

## Mechanics

- [M_Assembly](../../../../02_Systems/Crafting/M_Assembly.md): joining the parts.
- [M_Instant_Interaction](../../../../02_Systems/Interaction/M_Instant_Interaction.md): placing the parts and striking.

## UI

[UI_Assembly_Bench](../../../../05_UI/World/UI_Assembly_Bench.md)

## Art & Audio References

- Look: [L00_Props › Workstations](../../../../../Art_Direction/02_Locations/L00_Workshop/L00_Props.md#workstations).

## Appears In

- [L00_Workshop](../../../../04_Locations/L00_Workshop/L00_Workshop.md)
- [F02_Weapon_Crafting](../../../../01_Features/F02_Weapon_Crafting.md)
