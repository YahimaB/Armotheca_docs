---
id: M_Weapon_Modifiers
type: mechanic
system: Crafting
status: Draft
---

# Weapon Modifiers

> **System:** [_Crafting_System](_Crafting_System.md) · **Technical:** [_Crafting_Module › Modifiers](../../../Technical_Design/Crafting/_Crafting_Module.md#modifiers)

## Summary

What makes one weapon fight differently from another is the modifiers it carries. There are four groups; a weapon carries at most one modifier of each, and every modifier is made from materials of the workshop's chains.

## Rules

1. **Four groups.**

   | Group | What it changes | Stays on the weapon |
   | --- | --- | --- |
   | Basic | Plain numbers of the attack: damage, attack speed, armour, critical hits | For good |
   | Shape | Reach, range and size of the attack | For good |
   | On-hit Element | The status a hit leaves on the target | A few expeditions |
   | On-hit Action | What the hit does next | A few expeditions |

2. **At most one modifier of each group per weapon**, so a weapon carries up to four.
3. **A modifier is made from its materials.** Making it uses them up.

   ★ marks the modifier of its tier that changes how the weapon plays.

   | Modifier | Group | Tier | Made from |
   | --- | --- | --- | --- |
   | Heavy | Basic | I | Iron Ingot |
   | ★ Pierce | On-hit Action | I | Forged Head |
   | Long | Shape | I | Turned Shaft |
   | Swift | Basic | II | Leather + Hide Glue |
   | Impact | On-hit Action | II | Wire |
   | ★ Forked | Shape | II | Rivets + Forged Head |
   | Keen | Basic | III | Cast Steel |
   | Burn | On-hit Element | III | Brimstone Powder |
   | ★ Burst | On-hit Action | III | Blasting Powder |
   | ★ Ring | Shape | IV | Maelstrom Draught |
   | Hard | Basic | IV | Quenched Steel |
   | Hex | On-hit Element | IV | Hexed Steel |
   | Shock | On-hit Element | V | Charged Shard + Filament |
   | ★ Seeking | Shape | V | Attuned Shard + Quicksilver |
   | Slayer | Basic | V | Star-steel |
   | ★ Chain | On-hit Action | VI | Wisp Rune |
   | Focused | Shape | VI | Lens |
   | Quell | On-hit Element | VI | Blessed Steel |
   | Broad | Shape | VII | Rimed Steel |
   | ★ Echo | On-hit Action | VII | Twin Shards |
   | Chill | On-hit Element | VII | Frost Draught |
   | Layered | Basic | VIII | Layered Billet |
   | ★ Hunger | On-hit Action | VIII | Living Graft + Spent Shard |
   | Sunder | On-hit Element | VIII | Aged Vitriol |

4. **The material explains the effect.** A modifier does what its material would do: an ingot's weight makes a weapon Heavy, a wire spring gives Impact, a wisp bound into a rune leaps on as Chain. What each modifier does in a fight: [M_Attack_Modifiers](../Combat/M_Attack_Modifiers.md) for Basic, Shape and On-hit Action, [M_Element_Effects](../Combat/M_Element_Effects.md) for On-hit Element.
5. **Each modifier is its own research** ([M_Research](../Progression/M_Research.md)). The team can make a modifier once it is researched and its materials are at hand.
6. **A modifier is worked into a component.** The component goes back onto the station that makes it, together with one unit of each of the modifier's materials: a Blade onto the Rune Anvil, a Hilt or a shaft onto the Carving Spindle, a Core onto the Spirit Stand ([M_Resource_Processing › Components](../Processing/M_Resource_Processing.md#components)). Either component of a weapon can take any modifier.
7. **A component carries at most two modifiers.** A full weapon therefore needs both of its components worked on, and both of their lines matter.
8. **The weapon carries what its two components carry.** Two components that both carry a modifier of the same group cannot be joined ([M_Assembly](M_Assembly.md)).
9. **A finished weapon goes to the same stations.** It is put onto the station of either of its components with a modifier's materials, and the modifier goes into that component. This is how a faded treatment is put on again, and why it matters which half carries it: a component that already holds two others takes no third.
10. **A helper can do it.** Working a modifier in is station work, so a Bound Tool does it as well as a player. It has no timing and leaves the component's Quality as it is.
11. **Basic and Shape are part of the weapon.** They are put on once and stay.
12. **On-hit Element and On-hit Action are treatments, and treatments fade.** A treatment lasts a few expeditions, the same number for an Element and an Action, and how many depends on the timber of the weapon's foundation: a later timber holds a treatment longer ([M_Resource_Processing › Components](../Processing/M_Resource_Processing.md#components)). After the last one the weapon carries nothing in that group until it is treated again, with the same modifier or another.
13. **An expedition counts for a weapon when its wielder enters a realm with it in a weapon slot,** or puts it into a slot inside the realm. It counts once per expedition, whoever carries the weapon and however often they go in and out, and a treatment works to the end of its last expedition.
14. **A new modifier replaces the old one of its group,** in whichever of the two components the old one sits. The old one is lost.
15. **A modifier's strength is a constant of the modifier**, not a stat of the weapon. Quality and Base Damage are still the only two stats ([M_Quality](M_Quality.md)).
16. **The realms answer back.** A door forecasts which treatments the horde is hardened against and which it is weak to ([M_Horde_Forecast](../Exploration/M_Horde_Forecast.md)), so no treatment is the best one for long.

## Tunable Parameters

Values: [Crafting › Foundation Timber](../../06_Balancing/Crafting.md#foundation-timber), [Combat › Weapon Modifiers](../../06_Balancing/Combat.md#weapon-modifiers)

| Parameter | Meaning |
| --- | --- |
| Treatment life | How many expeditions an On-hit Element or an On-hit Action lasts, per timber of the foundation |

## Edge Cases

- A weapon delivered to a client leaves with the modifiers it carries at that moment. A treatment whose last expedition is over does not count any more; on a client's weapon nothing fades.
- A treatment put onto a component starts to count only when the component is part of a weapon: a stock of treated Blades keeps for ever.
- A weapon that stays in the workshop does not lose treatment life: only expeditions it is carried on count.

## Feedback

A weapon shows what it carries: its shape for Basic and Shape, a glow in the colour of its Element ([Colour and Light §3](../../../Art_Direction/00_Basics/Colour_and_Light.md#3-element-colours)) and a fitting for its Action. A fading treatment dims before it is gone.

## UI

- [UI_Weapon_Modifiers](../../05_UI/Widgets/UI_Weapon_Modifiers.md): what a weapon carries and how much life its treatments have left.

## Dependencies

- [M_Resource_Processing](../Processing/M_Resource_Processing.md): the chains that make the materials, and the three stations where a modifier is worked in.
- [M_Assembly](M_Assembly.md): the weapon the modifiers go on.
- [M_Research](../Progression/M_Research.md): unlocks each modifier.

## Used By

- [F02_Weapon_Crafting](../../01_Features/F02_Weapon_Crafting.md), [F04_Combat](../../01_Features/F04_Combat.md)

## Open Questions

- Rule 2 is right for now: is one modifier per group enough to the end, or may a late weapon carry two of one group?
- Is a modifier of every group on one weapon too much to read on screen with four players?
