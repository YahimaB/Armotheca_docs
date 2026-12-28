---
id: M_Material_States
type: mechanic
system: Processing
status: Draft
---

# Material States and Conditions

> **System:** [_Processing_System](_Processing_System.md) · **Technical:** [_Processing_Module › Material Rules](../../../Technical_Design/Processing/_Processing_Module.md#material-rules)

## Summary

Every material is in one of eight states, which decides how it is moved and kept, and can carry conditions that fade. Keeping a condition alive from the station that gives it to the station that needs it is what makes a long chain worth building.

## Rules

1. **A state is what a material is.** It decides how the material is moved, where it is kept and what goes wrong with it, so every new state is a new problem of moving and storing. The vessels, links and stores of each state, and what goes wrong on the way: [M_Material_Transport](M_Material_Transport.md).

   | State | Examples | How it is moved | Tier |
   | --- | --- | --- | --- |
   | Solid | Ore, ingot, timber, pelt, bone, crystal, plate, wire | Carried bare | I |
   | Flame | Fire, embers, arc, cold fire | Lives in a station and is fed | I |
   | Paste | Resin, amalgam, clay, slurry, glue, wax | In a Pot, before it sets | II |
   | Molten | Molten metal, molten glass, lava | Poured: a Ladle or a Channel | III |
   | Powder | Ash, flux, salts, soot, ground crystal, bone meal | In a Sack, or down a Hopper | III |
   | Liquid | Water, oil, ichor, sap, acid, quicksilver, essence in solution | In a Phial, or through a Pipe | IV |
   | Essence | A mob's essence, a bound spirit, charge | Inside a holder, carried like a solid | V |
   | Vapour | Smoke, steam, fumes, mist, breath | Caught where it rises, then carried as a wisp in a Jar | VI |

2. **A condition is something a material has for a while**, on top of its state. A material can carry several.

   | Condition | What it means | Gained by | Lost by | Tier |
   | --- | --- | --- | --- | --- |
   | Hot | Workable, glowing | Any fire | Time, distance | I |
   | Bound | Holds a spirit that acts for the team | Binding | Release, the vessel breaking | II |
   | Volatile | Bursts when shaken, heated or dropped | Concentrating, charging | Diluting, sealing | III |
   | Pure | Free of taint; gives the full effect | Filtering, distilling, cleansing | Touching anything tainted | IV |
   | Tainted | Carries corruption; spoils its neighbours | Realm raws, rot | Purifying | IV |
   | Cursed | Takes Hex work | A curse rite, a sacrifice | Cleansing | IV |
   | Charged | Holds energy | A dynamo, a storm | Use, grounding, time | V |
   | Attuned | Belongs to one Element | A bath, a rite, the realm it came from | Purifying | V |
   | Blessed | Takes Holy work | Consecration | Taint | VI |
   | Cold | Chilled or frozen; brittle, preserved | Ice, cold fire | Time outside the cold | VII |
   | Sealed | Its other conditions no longer fade | Wax, resin, a ward | Breaking the seal | VII |
   | Living | Grows, heals, can die | Growing, grafting, feeding | Starving, heat, cold | VIII |
   | Aged | Matured; stronger than fresh | Time in a cask or cellar | Nothing | VIII |
   | Spent | Used up, but not gone | Use as a reagent | Regeneration | VIII |

3. **A Stand lays a condition on whatever is put on it** and never changes the material itself ([M_Resource_Processing](M_Resource_Processing.md#station-kinds)). Thirteen of the fourteen conditions are laid by a stand. There are eight stands: three of them lay more than one condition and are set to one, like any station that makes several things ([M_Resource_Processing › Chains](M_Resource_Processing.md#chains)).

   | Stand | Condition | Tier | Example |
   | --- | --- | --- | --- |
   | Ember Stand | Hot | I | Iron Ingot → Glowing Ingot; any other blade metal is made Hot the same way |
   | Spirit Stand | Bound | II | Forged Head → Bound Tool, which works a station alone; Wire → Core, with a mob's essence bound into it |
   | Sky Stand, moonlight | Pure | IV | Essence → Moonwater; Taint is left |
   | Shadow Stand | Tainted | IV | Cast Steel → Blighted Steel, with the Taint the Sky Stand left |
   | Shadow Stand | Cursed | IV | Blighted Steel → Hexed Steel |
   | Sky Stand, storm light | Charged | V | Shard → Charged Shard |
   | Prism Stand | Attuned | V | Shard → Attuned Shard, which turns towards its Element |
   | Sky Stand, dawn light | Blessed | VI | Cast Steel → Blessed Steel |
   | Frost Stand | Cold | VII | Cast Steel → Rimed Steel, Shard → Frozen Shard |
   | Ward Stand | Sealed | VII | Frozen Shard → Warded Shard, which stays frozen |
   | Hourglass Stand | Living | VIII | Leather → Living Graft: the graft takes in the year that passes on the stand |
   | Hourglass Stand | Aged | VIII | Sap → Aged Vitriol |
   | Shadow Stand | Spent | VIII | Charged Shard → Spent Shard, empty and thirsty; the charge is kept |

4. **Volatile has no stand:** Blasting Powder has it by itself, from the moment it is mixed.
5. **A stand takes the pairs the technology tree names, and three stands take more:** the Ember Stand heats every blade metal, the Frost Stand freezes every liquid into a block, and the Ward Stand seals everything that would fade. The Sky Stand, set to moonlight, also takes the taint out of anything Tainted, and the Thaw Font thaws any frozen liquid, sealed or not. Every other pair is refused; it is room for alternate recipes.
6. **Conditions fade.** A condition is lost as its row says, so the station that needs it has to stand close to the station that gives it, or the material has to be Sealed first ([M_Material_Transport](M_Material_Transport.md)).
7. **A material has one clock.** Three conditions fade with time: Hot, Cold and Charged. A paste and a molten metal set, and a wisp thins out, on the same clock. No material of the tree has two of these at once, so a player watches one thing per item. The clock does not run while the material still lies on the station that gave it the condition; it starts when the material is taken away, and stops for good when the work on it begins.
8. **A faded condition only costs the step again.** The material is the plain one again and goes back to its stand. Nothing is spoiled by waiting.
9. **Conditions that exclude each other:** Hot and Cold, Pure and Tainted, Blessed and Cursed, Charged and Spent. The new one takes the place of the old one. All others can lie on one material together, but a recipe takes exactly the conditions it names, apart from Sealed, which never gets in the way.
10. **The rooms have no ceiling.** Nothing can be caught under a roof: Smoke drifts off into the void unless a Wisp Snare binds it at once, and the Sky Stand works by the light of the open sky: moon, storm and dawn. The dome of the Workshop Hall is open enough for it, so it stands in the hall as well as in a void room.

## Tunable Parameters

Values: [Processing › Clocks](../../06_Balancing/Processing.md#clocks)

| Parameter | Meaning |
| --- | --- |
| Fade time | How long Hot, Cold and Charged last once the material leaves its source |

## Feedback

A condition shows on the material itself: a glow for Hot, frost for Cold, sparks for Charged. A stand shows the sign of its condition floating above it ([L00_Props › Stations of the Technology Tree](../../../Art_Direction/02_Locations/L00_Workshop/L00_Props.md#stations-of-the-technology-tree)).

## Dependencies

- [M_Resource_Processing](M_Resource_Processing.md): the stations that give and need conditions.
- [M_Research](../Progression/M_Research.md): the tier that brings each state and condition.
- [M_Material_Transport](M_Material_Transport.md): how each state is moved and kept.

## Used By

- [F02_Weapon_Crafting](../../01_Features/F02_Weapon_Crafting.md)
