---
id: M_Harvest_Rigs
type: mechanic
system: Exploration
status: Draft
---

# Harvest Rigs

> **System:** [_Exploration_System](_Exploration_System.md) · **Technical:** [_Exploration_Module](../../../Technical_Design/Exploration/_Exploration_Module.md)

## Summary

Players plant a rig in a realm. It sends raw materials home by itself until the horde overruns it.

## Rules

1. **A rig is planted by a player, in a realm.** It is carried in and set up by hand.
2. **A planted rig gathers and sends home** the raws of the place where it stands, without a player beside it.
3. **The horde ends it.** Mobs attack a rig, and a rig that is overrun stops and is lost.
4. **Rigs are how the workshop gets quantity.** The chains of the technology tree need more raws than hands can carry ([M_Resource_Processing](../Processing/M_Resource_Processing.md)); a rig gives that, and defending it gives the expedition a place to hold.
5. **Raws still come only from the realms.** The workshop and its void rooms never gather ([Vision › Locked Constraints](../../00_Overview/Vision.md#locked-constraints)).

## Tunable Parameters

Values are not set yet.

| Parameter | Meaning |
| --- | --- |
| Yield | How much a rig sends home, and how often |
| Health | How much the horde has to deal to overrun it |
| Rigs per realm | How many can stand at once |

## UI

- The state of a planted rig has no display yet: [_UI_Flow › Screens](../../05_UI/_UI_Flow.md#screens).

## Dependencies

- [M_Harvesting](M_Harvesting.md), [M_Node_Spawning](M_Node_Spawning.md): the nodes a rig stands at.
- [M_Mob_Spawning](M_Mob_Spawning.md), [M_Realm_Pressure](M_Realm_Pressure.md): the horde that overruns it.
- [E_Aether_Chute](../../03_Entities/Props/Interactive/E_Aether_Chute/E_Aether_Chute.md): the other way cargo goes home mid-run.

## Used By

- [F03_Expeditions](../../01_Features/F03_Expeditions.md)

## Open Questions

- What a rig is made from and at which tier it is researched ([M_Research](../Progression/M_Research.md)); the technology tree does not hold it yet.
- Does a rig stand on a node and deplete it, or gather from the ground of its band?
- A realm ends with its expedition ([M_Realm_Instancing](M_Realm_Instancing.md)). Does a rig work only while players are inside, or does it keep the realm open?
- Can a rig gather mob drops, or only what nodes give?
- Where the raws arrive: the door's receiving basket, like the Aether Chute's cargo?
- Can an overrun rig be repaired or picked up again?
