---
id: M_Weapon_Modifiers
type: mechanic
system: Crafting
status: Draft
---

# Weapon Modifiers

> **System:** [_Crafting_System](_Crafting_System.md) · **Technical:** [_Crafting_Module](../../../Technical_Design/Crafting/_Crafting_Module.md)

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
6. **A modifier is worked into a component.** The component goes back onto the station that makes it, together with the modifier's materials: a Blade onto the Rune Anvil, a Hilt or a shaft onto the Carving Spindle, a Core onto the Spirit Stand ([M_Resource_Processing › Components](../Processing/M_Resource_Processing.md#components)). Either component of a weapon can take any modifier.
7. **The weapon carries what its two components carry.** Two components that both carry a modifier of the same group cannot be joined ([M_Assembly](M_Assembly.md)).
8. **A finished weapon goes to the same stations.** It is put onto the station of either of its components with a modifier's materials. This is how a faded treatment is put on again.
9. **A helper can do it.** Working a modifier in is station work, so a Bound Tool does it as well as a player.
10. **Basic and Shape are part of the weapon.** They are put on once and stay.
11. **On-hit Element and On-hit Action are treatments, and treatments fade.** A treatment lasts a few expeditions, and how many depends on the timber of the weapon's foundation: a later timber holds a treatment longer ([M_Resource_Processing › Components](../Processing/M_Resource_Processing.md#components)); then the weapon carries nothing in that group until it is treated again, with the same modifier or another.
12. **A new modifier replaces the old one of its group.** The old one is lost.
13. **A modifier's strength is a constant of the modifier**, not a stat of the weapon. Quality and Base Damage are still the only two stats ([M_Quality](M_Quality.md)).
14. **The realms answer back.** A door forecasts which treatments the horde is hardened against and which it is weak to ([M_Horde_Forecast](../Exploration/M_Horde_Forecast.md)), so no treatment is the best one for long.

## Tunable Parameters

Values are not set yet.

| Parameter | Meaning |
| --- | --- |
| Treatment life | How many expeditions an On-hit Element or an On-hit Action lasts, per timber of the foundation ([Crafting › Foundation Timber](../../06_Balancing/Crafting.md#foundation-timber)) |
| Materials per modifier | How much of each material one modifier takes |

## Edge Cases

- A weapon delivered to a client leaves with the modifiers it carries at that moment.
- A weapon that stays in the workshop does not lose treatment life: only expeditions it is carried on count.

## Feedback

A weapon shows what it carries: its shape for Basic and Shape, a glow in the colour of its Element ([Colour and Light §3](../../../Art_Direction/00_Basics/Colour_and_Light.md#3-element-colours)) and a fitting for its Action. A fading treatment dims before it is gone.

## UI

- The modifiers of a weapon and the life of its treatments have no display yet: [_UI_Flow › Screens](../../05_UI/_UI_Flow.md#screens).

## Dependencies

- [M_Resource_Processing](../Processing/M_Resource_Processing.md): the chains that make the materials, and the three stations where a modifier is worked in.
- [M_Assembly](M_Assembly.md): the weapon the modifiers go on.
- [M_Research](../Progression/M_Research.md): unlocks each modifier.

## Used By

- [F02_Weapon_Crafting](../../01_Features/F02_Weapon_Crafting.md), [F04_Combat](../../01_Features/F04_Combat.md)

## Open Questions

- May one component carry all four modifiers, or at most two, so that both components and both of their lines matter?
- Does working a modifier in touch the component's Quality, or need a timing of its own ([M_Processing_Mini_Game](../Processing/M_Processing_Mini_Game.md))?
- Rule 2 is a working assumption: is one modifier per group right, or may a late weapon carry two of one group?
- Rule 12 and both edge cases are working assumptions too.
- How many expeditions a treatment lasts on each timber, and whether the count is the same for an Element and an Action.
- Does a letter ask for modifiers ([M_Commission_Criteria](../Orders/M_Commission_Criteria.md)), and does a treatment fade on a client's weapon?
- Is a modifier of every group on one weapon too much to read on screen with four players?
- Does a modifier show in the weapon's name ([M_Weapon_Naming](M_Weapon_Naming.md))?
