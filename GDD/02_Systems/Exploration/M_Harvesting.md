---
id: M_Harvesting
type: mechanic
system: Exploration
status: Draft
---

# Harvesting

> **System:** [_Exploration_System](_Exploration_System.md) · **Technical:** [Resource_Nodes](../../../Technical_Design/Exploration/Resource_Nodes.md)

## Summary

Players hold interact on a resource node to strike it with a contextual tool. It drops its yield bit by bit until it is empty and breaks.

## Rules

1. Harvesting is a **continuous interaction** ([M_Continuous_Interaction](../Interaction/M_Continuous_Interaction.md)): the player holds interact and the character performs repeated strikes with a contextual tool (pickaxe for veins, axe for flora). Each strike is one hit.
2. The strikes bring the node's yield out bit by bit ([The Node Inventory](#the-node-inventory)). When its hits are exhausted, the node is empty and breaks.
3. A limited number of players can harvest the same node together; each adds strikes.
4. Releasing the button, or an attack of an Elemental Beast, an Apex Guardian or a spitter, interrupts harvesting; hits already dealt are kept. The touch of a horde mob hurts but does not interrupt. The harvester stands still, and that is the risk: the horde closes in meanwhile ([M_Mob_Spawning](M_Mob_Spawning.md)).
5. The harvester's weapons keep attacking while they strike the node ([M_Auto_Attack](../Combat/M_Auto_Attack.md)), and teammates can stand guard.
6. Harvested nodes **do not regrow** during the same expedition, so the longer a team stays, the further they must travel for the next node while Realm Pressure rises.
7. **Yields:** each node type has a drop table, from which its node inventory is filled — a guaranteed main material plus chance-based extras (e.g. a tree of L01 always yields its timber, sometimes Bark and more rarely Sap). Rare node variants (glowing) give the same material in larger quantity or a rare extra.
8. Starting to harvest a node wakes ambushers hidden next to it ([M_Mob_Spawning](M_Mob_Spawning.md)).

## The Node Inventory

What a node still has to give is in its node inventory, an inventory with one group of slots, the yield slots ([M_Inventory › Inventories](../Inventory/M_Inventory.md#inventories)).

- **Filled once:** when the realm opens ([M_Node_Spawning](M_Node_Spawning.md)). Nothing is put in later.
- **Slot count:** as many units as the node was given ([Exploration › Nodes](../../06_Balancing/Exploration.md#nodes)).
- **Item filter:** the materials of the node's drop table.
- **Clocks:** none runs. What a node gives has no clock.
- **Strikes take the units out.** They come out spread over the node's hits, the last of them with the last hit. Each one drops on the ground around the node, into the scene inventory of the realm ([M_Inventory › The Scene Inventory](../Inventory/M_Inventory.md#the-scene-inventory)). A player who walks over it takes it into the backpack ([M_Inventory_Player › Taking](../Inventory/M_Inventory_Player.md#taking)).
- **A node whose inventory is empty is used up.** A node that is left half harvested keeps the rest.
- **When the node goes before it is empty,** with an overrun rig ([M_Harvest_Rigs](M_Harvest_Rigs.md)) or with the realm, what is left in it is gone too.

## Player Input

Hold interact on a node.

## Tunable Parameters

Values: [Exploration › Nodes](../../06_Balancing/Exploration.md#nodes). 

## Feedback

Every strike has a crunch, a chip effect and visible damage on the node.

## UI

- [UI_Interaction_Prompt](../../05_UI/Hud/UI_Interaction_Prompt.md)

## Dependencies

- [M_Inventory](../Inventory/M_Inventory.md): the rules a node inventory follows, and the scene inventory its units drop into.
- Nodes: [E_Mineral_Vein](../../03_Entities/Props/Resource_Nodes/E_Mineral_Vein/E_Mineral_Vein.md), [E_Arcane_Flora](../../03_Entities/Props/Resource_Nodes/E_Arcane_Flora/E_Arcane_Flora.md)

## Used By

- [F03_Expeditions](../../01_Features/F03_Expeditions.md)

## Open Questions

- Is the contextual tool enough, or should tools be physical items players must bring (and can forget)?
- Should the same weapon used for fighting also act as the harvesting tool, or should harvesting stay purely contextual?
- Should yields scale with player count to keep 4-player sessions supplied?
