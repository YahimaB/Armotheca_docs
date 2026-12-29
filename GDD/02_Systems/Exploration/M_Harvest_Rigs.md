---
id: M_Harvest_Rigs
type: mechanic
system: Exploration
status: Draft
---

# Harvest Rigs

> **System:** [_Exploration_System](_Exploration_System.md) · **Technical:** [Resource_Nodes › Harvest Rigs](../../../Technical_Design/Exploration/Resource_Nodes.md#harvest-rigs)

## Summary

Players plant a rig on a resource node. It sends raw materials home by itself until the horde overruns it.

## Rules

1. **A rig is made in the workshop:** an imp that walks. The Rivet Stamp rivets an imp onto legs of a Turned Shaft ([_Item_List › Made Materials](../../03_Entities/Items/_Item_List.md#made-materials)). It belongs to Tier II, needs no research of its own, and can be made as soon as the Spirit Stand and the Rivet Stamp are researched.
2. **It is carried like any solid**, in a backpack slot, and a player plants it on a resource node with a short hold. That is as loud as a strike: whoever hides beside the node wakes up.
3. **A planted rig gathers what its node gives**, without a player beside it, and sends each unit to the receiving basket of the realm's door. It gives only the main material of the node, no extras.
4. **It does not use the node up:** the units it sends home are not taken from the node inventory ([M_Harvesting › The Node Inventory](M_Harvesting.md#the-node-inventory)). Nobody can harvest the node by hand while the rig stands there. A rig is worth more than the node, but only for a team that stays.
5. **The horde goes for it.** A mob walks at whatever is nearest, a player or a rig, and hurts it like a player, with the same moment of safety after each hit. A rig without health left is overrun: it breaks, and both the rig and its node are gone. It cannot be repaired or picked up again.
6. **It lasts as long as the expedition.** A rig that still stands at the end is lost with the realm ([M_Realm_Instancing](M_Realm_Instancing.md)); what it sent home stays. While all members are outside for a moment, during the entry window, it goes on working, and what is left of the horde goes on attacking it.
7. **Only a few stand at once** in one realm.
8. **Rigs are how the workshop gets quantity.** The chains of the technology tree need more raws than players can carry ([M_Material_Processing](../Processing/M_Material_Processing.md)); a rig gives that, and defending it gives the expedition a place to hold.
9. **Raws still come only from the realms.** The workshop and its void rooms never gather ([Vision › Locked Constraints](../../00_Overview/Vision.md#locked-constraints)), and mob drops still have to be fetched in person: no rig gathers them.

## Player Input

Hold the options button at a node with a rig in the backpack ([M_Targeting › Options](../Interaction/M_Targeting.md#options)). Holding interact still harvests the node.

## Tunable Parameters

Values: [Exploration › Harvest Rigs](../../06_Balancing/Exploration.md#harvest-rigs)

| Parameter | Meaning |
| --- | --- |
| Yield | How often a rig sends a unit home |
| Health | How much the horde has to deal to overrun it |
| Rigs per realm | How many can stand at once |

## Feedback

The rig works audibly, and a unit leaves it as a small light that flies towards the Entry. It cries out when it is hurt, so a team hears it across the realm.

## UI

- [UI_Rig_State](../../05_UI/World/UI_Rig_State.md)

## Dependencies

- [M_Harvesting](M_Harvesting.md), [M_Node_Spawning](M_Node_Spawning.md): the nodes a rig stands at.
- [M_Mob_Spawning](M_Mob_Spawning.md), [M_Realm_Pressure](M_Realm_Pressure.md): the horde that overruns it.
- [E_Aether_Chute](../../03_Entities/Props/Interactive/E_Aether_Chute/E_Aether_Chute.md): the other way cargo goes home mid-run, into the same basket.

## Used By

- [F03_Expeditions](../../01_Features/F03_Expeditions.md)
