---
id: M_Weapon_Modifiers
type: mechanic
system: Crafting
status: Draft
---

# Weapon Modifiers

> **System:** [_Crafting_System](_Crafting_System.md) · **Technical:** [_Crafting_Module › Modifiers](../../../Technical_Design/Crafting/_Crafting_Module.md#modifiers), [_Processing_Module › Works](../../../Technical_Design/Processing/_Processing_Module.md#works)

## Summary

What makes one weapon fight differently from another is the modifiers it carries. There are four groups, a weapon carries at most one modifier of each, and every modifier is made from materials of the workshop's chains.

**Contents:** [Groups](#groups) · [The Modifiers](#the-modifiers) · [Carrying Modifiers](#carrying-modifiers) · [Working One In](#working-one-in) · [Treatments](#treatments)

## Groups

| Group | What it changes | Stays on the weapon |
| --- | --- | --- |
| Basic | Plain numbers of the attack: damage, attack speed, armour, critical hits | For good |
| Shape | Reach, range and size of the attack | For good |
| Element (on hit) | The status a hit leaves on the target | A few expeditions |
| Action (on hit) | What the hit does next | A few expeditions |

What each modifier does in a fight: [M_Attack_Modifiers](../Combat/M_Attack_Modifiers.md) for Basic, Shape and Action, [M_Element_Effects](../Combat/M_Element_Effects.md) for Element.

**A modifier's strength is a constant of the modifier,** not a stat of the weapon ([M_Quality › What Is No Stat](M_Quality.md#what-is-no-stat)).

## The Modifiers

The material explains the effect: an ingot's weight makes a weapon Heavy, a wire spring gives Impact, smoke bound into a rune leaps on as Chain.

★ marks a modifier that changes how the weapon plays. "In the game" says whether it can be worked in on this branch: those can whose material a station of the workshop makes ([Waits for Later Steps](#waits-for-later-steps)).

| Modifier | Group | Made from | In the game |
| --- | --- | --- | --- |
| Heavy | Basic | Iron Ingot | Yes |
| ★ Pierce | Action | Forged Head | Yes |
| Long | Shape | Turned Shaft | Yes |
| Swift | Basic | Leather + Hide Glue |  |
| Impact | Action | Wire | Yes |
| ★ Forked | Shape | Rivets + Forged Head |  |
| Keen | Basic | Cast Steel | Yes |
| Burn | Element | Brimstone Powder | Yes |
| ★ Burst | Action | Blasting Powder | Yes |
| ★ Ring | Shape | Maelstrom Draught |  |
| Hard | Basic | Quenched Steel |  |
| Hex | Element | Hexed Steel |  |
| Shock | Element | Charged Shard + Filament |  |
| ★ Seeking | Shape | Attuned Shard + Quicksilver |  |
| Slayer | Basic | Star-steel | Yes |
| ★ Chain | Action | Smoke Rune |  |
| Focused | Shape | Lens |  |
| Quell | Element | Blessed Steel |  |
| Broad | Shape | Rimed Steel |  |
| ★ Echo | Action | Twin Shards |  |
| Chill | Element | Frost Draught |  |
| Layered | Basic | Layered Billet |  |
| ★ Hunger | Action | Living Graft + Spent Shard |  |
| Sunder | Element | Aged Vitriol |  |

**Heavy, Keen, Slayer and Layered are made from metals that also make Blades.** The two never get in each other's way: a Blade is forged from a Hot metal, and a modifier takes the metal cold.

## Carrying Modifiers

- **A weapon carries at most one modifier of each group,** so up to four.
- **A component carries at most two.** A full weapon therefore needs both of its components worked on, and both of their lines matter.
- **Any component can take any modifier.**
- **A weapon carries what its two components carry.** Two components that both carry a modifier of the same group cannot be joined ([M_Assembly › What the Bench Takes](M_Assembly.md#what-the-bench-takes)).

## Working One In

A modifier is worked into a component at the station that makes it: into a Blade at the Rune Anvil, into a Hilt or a shaft at the Carving Spindle, into a Core at the Spirit Stand. So these three stations stay busy however long the chains grow.

- **It is one work of the station,** "Work in a modifier", however many modifiers there are ([M_Material_Processing › One Work at a Time](../Processing/M_Material_Processing.md#one-work-at-a-time)).
- **The material decides which modifier it is.** The component goes in first; then the station takes the material of any modifier, and one unit of it is used up. What is left of the material stays for the next component, and comes out when the station is set to another work.
- **A finished weapon goes to the same stations.** The modifier goes into the component that the station makes: a sword at the Rune Anvil gets it into its Blade, at the Carving Spindle into its Hilt.
- **A new modifier takes the place of the one of its group,** in whichever of the two components the old one sits. The old one is lost.
- **The station refuses** a component that carries two others already, and a modifier that the item carries already. So no material is wasted.
- **It has no timing** and leaves the Quality as it is.

## Treatments

Basic and Shape modifiers are part of the weapon. Element and Action modifiers are treatments, and treatments fade.

- **A treatment lasts a few expeditions,** the same number for an Element and an Action.
- **How many depends on the timber of the weapon's foundation** ([Crafting › Foundation Timber](../../06_Balancing/Crafting.md#foundation-timber)). So a treatment on a loose component has no life yet: a stock of treated Blades keeps for ever.
- **Until expeditions are back nothing fades** ([Waits for Later Steps](#waits-for-later-steps)). The details of a weapon say how many expeditions its treatments will last.

## Tunable Parameters

Values: [Crafting › Foundation Timber](../../06_Balancing/Crafting.md#foundation-timber); how long working one in takes: [Processing › Stations](../../06_Balancing/Processing.md#stations)

| Parameter | Meaning |
| --- | --- |
| Treatment life | How many expeditions an Element or an Action lasts, per timber of the foundation |

## UI

- [UI_Weapon_Modifiers](../../05_UI/Widgets/UI_Weapon_Modifiers.md): what a component or a weapon carries, and how long its treatments last.

## Dependencies

- [M_Material_Processing](../Processing/M_Material_Processing.md): the chains that make the materials, and the three stations where a modifier is worked in.
- [M_Assembly](M_Assembly.md): the weapon that carries what its components carry.

## Used By

- [F02_Weapon_Crafting](../../01_Features/F02_Weapon_Crafting.md)

## Waits for Later Steps

What the design of modifiers holds on `master` and this branch does not have yet ([Rebuild_Plan](../../../Development_Phases/Rebuild_Plan.md#the-order)).

- **The other sixteen modifiers:** each with the station that makes its material. Those of two materials need a second slot for the second one.
- **What a modifier does in a fight,** and its values: with Combat. Until then it is seen in the name and the details only.
- **Fading,** with Exploration. An expedition counts for a weapon when its wielder enters a realm with it in a weapon slot, or puts it into a slot inside the realm; once per expedition, whoever carries the weapon and however often they go in and out. A treatment works to the end of its last expedition. After it the weapon carries nothing in that group until it is treated again. A weapon that stays in the workshop loses nothing. A treatment that has begun to fade can be put on anew, with the same modifier or another.
- **A door that forecasts** which treatments the horde is hardened against and weak to, so that no treatment is the best one for long: with Exploration.
- **Research:** each modifier is a research of its own. With Progression; until then the team can make every modifier that is in the game. The tier of each comes back with it.
- **An imp that works a modifier in:** with Transport.
- **A weapon that is delivered** leaves with the modifiers it carries at that moment, and on a client's weapon nothing fades: with Orders.
- **How a modifier looks on a weapon:** its shape for Basic and Shape, a glow for the Element, a fitting for the Action. With the art.

## Open Questions

- Is one modifier per group enough to the end, or may a late weapon carry two of one group?
- Is a modifier of every group on one weapon too much to read on screen with four players?
- A press at a station gives the first Blade of the backpack. Does a player with several need a window here too, as at the bench, to pick the one that gets the modifier?
