---
id: M_Resource_Processing
type: mechanic
system: Processing
status: Draft
---

# Resource Processing (Stations and Chains)

> **System:** [_Processing_System](_Processing_System.md) · **Technical:** [_Processing_Module › Architecture](../../../Technical_Design/Processing/_Processing_Module.md#architecture--implementation-approaches)

## Summary

Raw materials from the realms pass through chains of stations and become the materials that weapons and their modifiers are made from. Each station does one job, and old materials keep going into new ones.

## Rules

### Station Kinds

1. Every station is one of four kinds. A kind always works the same way, so a new station is understood at first sight.

   | Kind | What it does | Rule |
   | --- | --- | --- |
   | Maker | Works one material into another form: burns, forges, grinds, grows | One job |
   | Mixer | Joins two or more materials into one | The recipe and the ratio decide the result |
   | Stand | Lays a condition on whatever is put on it | Changes the condition, never the material; the condition fades again ([M_Material_States](M_Material_States.md)) |
   | Circle | Turns one material into another | Always at a loss |

2. The stations, their kind, their tier and what each one makes: [_Prop_List › Stations of the Technology Tree](../../03_Entities/Props/_Prop_List.md#stations-of-the-technology-tree). A station is unlocked by its own research ([M_Research](../Progression/M_Research.md)).

### Chains

3. **A recipe names what goes in, what comes out and what is left over.** A material takes one to three inputs and leaves at most one leftover. Every recipe: [_Item_List › Materials](../../03_Entities/Items/_Item_List.md#materials).
4. **Raws come only from the realms** ([_Item_List › Raw Materials](../../03_Entities/Items/_Item_List.md#raw-materials); where in the realms is open): carried home by players, sent through the Aether Chute, or sent by a rig ([M_Harvest_Rigs](../Exploration/M_Harvest_Rigs.md)).
5. **Old materials stay in use.** Every material goes into a later material or into a weapon modifier. Charcoal of Tier I feeds the melt of Tier III and the Blasting Powder; Cast Steel of Tier III goes into six later materials.
6. **Leftovers are not waste.** Three stations leave something over, and another station takes it:

   | Leftover | Left by | Taken by |
   | --- | --- | --- |
   | Smoke | Cinder Kiln, Emberheart Forge (I) | Wisp Snare (VI) → Smoke Wisp |
   | Slag | Mingling Crucible (III) | Grinding Maw (III) → Flux, ground with Obsidian |
   | Taint | Moon Stand (IV) | Blight Stand (IV) → Blighted Steel |

### Components

7. **The five components are made at three stations**, like any material:

   | Component | Station | From | Tier |
   | --- | --- | --- | --- |
   | Blade | Rune Anvil | A blade metal made Hot, hammered long and flat | I |
   | Hilt, Short Shaft, Long Shaft | Carving Spindle | A Turned Shaft of any timber, sawn to length; the output is chosen | I |
   | Core | Spirit Stand | Wire, with a mob's essence bound into the cage | II |

8. **Swords first.** Tier I makes Blades and Hilts; the Core of Tier II adds wands and staves.
9. **A component comes in several stocks**, and its station takes any of them:

   | Component | Stock | What the stock sets |
   | --- | --- | --- |
   | Blade | A blade metal: Iron Ingot (I), Cast Steel (III), Star-steel (V), Layered Billet (VIII). The Ember Stand makes any of them Hot | Base Damage ([Crafting › Payload Damage](../../06_Balancing/Crafting.md#payload-damage)) |
   | Core | An essence: Verdant Essence (II), Salamander Ichor (IV), Wraith Essence (VII), Void Slime Core (VIII) | Base Damage |
   | Hilt, Short Shaft, Long Shaft | A timber, one for each realm: Ironwood (I), Ash Wood (III), Ebony (V), Willow (VII) | How long the weapon's treatments last ([M_Weapon_Modifiers](../Crafting/M_Weapon_Modifiers.md)) |

   A stock sets one constant and nothing else. A different substance makes a different component; a condition laid on a substance (Quenched, Rimed, Blessed, Hexed) makes a modifier, never a component.
10. **Every chain ends at one of the three.** A modifier's materials are worked into a component, or into a finished weapon, at the station that makes the component ([M_Weapon_Modifiers](../Crafting/M_Weapon_Modifiers.md)). So the stations of Tiers I and II stay the busiest in the workshop however far the tree has grown.
11. **Components are factory goods.** A Bound Tool makes them and works modifiers into them, at Standard. Hands are needed for more than Standard, and for joining the two components into a weapon ([M_Assembly](../Crafting/M_Assembly.md)).

### Hands and Helpers

12. **Loading and unloading a station are instant interactions; working it is a continuous one.** A second player at a station speeds it up where the station allows it.
13. **Only hands make a part better than Standard.** A player at a station can play its timing and reach Masterwork or Flawless ([M_Processing_Mini_Game](M_Processing_Mini_Game.md)).
14. **A Bound Tool works a station alone.** It is a Forged Head with a spirit bound into it at the Spirit Stand. What it makes is always Standard.
15. **An imp carries between stations.** A Bound Tool does no carrying, and an imp works no station ([M_Material_Transport](M_Material_Transport.md)).

## Player Input

Load and unload: [M_Instant_Interaction](../Interaction/M_Instant_Interaction.md). Work: [M_Continuous_Interaction](../Interaction/M_Continuous_Interaction.md).

## Tunable Parameters

Values: [Processing › Stations](../../06_Balancing/Processing.md#stations)

| Parameter | Meaning |
| --- | --- |
| Duration | How long one job of a station takes |
| Max helpers | How many players can work a station together |
| Ratio | How much of each input a Mixer takes |
| Loss | How much a Circle gives back for what goes in |

## UI

- [UI_Interaction_Prompt](../../05_UI/Hud/UI_Interaction_Prompt.md)

## Dependencies

- Inputs from [M_Harvesting](../Exploration/M_Harvesting.md), mob drops ([_Mob_Roster](../../03_Entities/Mobs/_Mob_Roster.md)) and [M_Harvest_Rigs](../Exploration/M_Harvest_Rigs.md).
- [M_Material_States](M_Material_States.md): what a state and a condition ask of a chain.
- [M_Material_Transport](M_Material_Transport.md): how a material gets from one station to the next.
- [M_Operations](M_Operations.md): what a station can do to a material.

## Used By

- [F02_Weapon_Crafting](../../01_Features/F02_Weapon_Crafting.md)

## Open Questions

- Where every raw comes from ([_Item_List › Gaps](../../03_Entities/Items/_Item_List.md#gaps)).
- Keen, Slayer and Layered are made from metals that also make Blades. Cast Steel worked into a Cast Steel Blade is allowed for now; if it confuses, those three modifiers need other materials.
- Does a Turned Shaft, a Glowing Ingot and a Core keep the name of its stock as a material of its own (an Ebony Turned Shaft), or is the stock a property of the one material?
- A Stand otherwise lays a condition and never changes a material. Is the Spirit Stand the right place to make a Core and to work modifiers into it, or does the Core need a station of its own?
- How much of a Turned Shaft a Hilt, a Short Shaft and a Long Shaft each take.
- How a Bound Tool relates to the rune engines of the [Void Factory prototype](../../../Development_Phases/Prototype_Void_Factory.md): the same thing under a new name, or a first step towards them?
- Which stations take a helper, and which can run without anyone once loaded.
- Ratios of the Mixers and the loss of each Circle.
