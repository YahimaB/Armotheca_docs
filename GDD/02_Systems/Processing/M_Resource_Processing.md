---
id: M_Resource_Processing
type: mechanic
system: Processing
status: Draft
---

# Resource Processing (Stations and Chains)

> **System:** [_Processing_System](_Processing_System.md) · **Technical:** [_Processing_Module › Stations](../../../Technical_Design/Processing/_Processing_Module.md#stations)

## Summary

Raw materials from the realms pass through chains of stations and become the materials that weapons and their modifiers are made from. Each station does one job, and old materials keep going into new ones.

## Rules

### Station Kinds

1. Every station is one of four kinds. A kind always works the same way, so a new station is understood at first sight.

   | Kind | What it does | Rule |
   | --- | --- | --- |
   | Maker | Works one material into another form: burns, forges, grinds, grows | One job |
   | Mixer | Joins two or more materials into one | The recipe and the ratio decide the result; units go in one by one, in any order |
   | Stand | Lays a condition on whatever is put on it | Changes the condition, never the material; the condition fades again ([M_Material_States](M_Material_States.md)) |
   | Circle | Turns one material into another | Always at a loss: at least two units go in for one that comes out |

2. The stations, their kind, their tier and what each one makes: [_Prop_List › Stations of the Technology Tree](../../03_Entities/Props/_Prop_List.md#stations-of-the-technology-tree). A station is unlocked by its own research ([M_Research](../Progression/M_Research.md)). Five stations learn more works in later tiers, each by a research of its own: the Whirling Cauldron, the Mingling Crucible, the Sky Stand, the Shadow Stand and the Transmutation Circle. Such a station is set to one of its works like any station that makes several things ([Chains](#chains)), so a team that wants two of them at once builds the station twice.

### Chains

3. **A recipe names what goes in, what comes out and what is left over.** A job takes one to three units, gives one unit and leaves at most one leftover. Every recipe: [_Item_List › Materials](../../03_Entities/Items/_Item_List.md#materials).
4. **A station is set to one product.** Where a station can make several things, a player chooses which, and the station keeps the choice. It takes only what that product needs, from hands, imps and links alike. If a player puts something on an empty station that only another of its products needs, the station switches to that product by itself; an imp or a link never switches it.
5. **Raws come only from the realms** ([_Item_List › Raw Materials](../../03_Entities/Items/_Item_List.md#raw-materials)): carried home by players, sent through the Aether Chute, or sent by a rig ([M_Harvest_Rigs](../Exploration/M_Harvest_Rigs.md)).
6. **Old materials stay in use.** Every material goes into a later material or into a weapon modifier. Charcoal of Tier I feeds the melt of Tier III and the Blasting Powder; Cast Steel of Tier III goes into six later materials.
7. **Leftovers are not waste.** Four stations leave something over, and another station takes it:

   | Leftover | Left by | Taken by |
   | --- | --- | --- |
   | Smoke | Cinder Kiln, Emberheart Forge (I) | Wisp Snare (VI) → Smoke Wisp |
   | Slag | Mingling Crucible (III) | Grinding Maw (III) → Flux, ground with Obsidian |
   | Taint | Sky Stand (IV), set to moonlight | Shadow Stand (IV) → Blighted Steel |

   Slag and Taint pile up on a small tray beside the station. A full tray stops the station until somebody takes something off it, so a leftover is a line of its own to build, or a walk to the Void Bin. Smoke never stops anything: what no Wisp Snare catches is gone.

### Components

8. **The five components are made at three stations**, like any material:

   | Component | Station | From | Tier |
   | --- | --- | --- | --- |
   | Blade | Rune Anvil | A blade metal made Hot, hammered long and flat | I |
   | Hilt, Short Shaft, Long Shaft | Carving Spindle | A Turned Shaft of any timber, sawn to length; the output is chosen | I |
   | Core | Spirit Stand | Wire, with a mob's essence bound into the cage | II |

9. **Swords first.** Tier I makes Blades and Hilts; the Core of Tier II adds wands and staves.
10. **A component comes in several stocks**, and its station takes any of them:

   | Component | Stock | What the stock sets |
   | --- | --- | --- |
   | Blade | A blade metal: Iron Ingot (I), Cast Steel (III), Star-steel (V), Layered Billet (VIII). The Ember Stand makes any of them Hot | Base Damage ([Crafting › Payload Damage](../../06_Balancing/Crafting.md#payload-damage)) |
   | Core | An essence: Verdant Essence (II), Salamander Ichor (IV), Wraith Essence (VII), Void Slime Core (VIII) | Base Damage |
   | Hilt, Short Shaft, Long Shaft | A timber, one for each realm: Ironwood (I), Ash Wood (III), Ebony (V), Willow (VII) | How long the weapon's treatments last ([M_Weapon_Modifiers](../Crafting/M_Weapon_Modifiers.md)) |

   The stock is a property of the one material or component, not a material of its own: a Turned Shaft of Ebony is a Turned Shaft, works for the modifier Long like any other, and makes an Ebony Hilt. A stock sets one constant and nothing else. A different substance makes a different component; a condition laid on a substance (Quenched, Rimed, Blessed, Hexed) makes a modifier, never a component.
11. **Every chain ends at one of the three.** A modifier's materials are worked into a component, or into a finished weapon, at the station that makes the component ([M_Weapon_Modifiers](../Crafting/M_Weapon_Modifiers.md)). So the stations of Tiers I and II stay the busiest in the workshop however far the tree has grown.
12. **Components are factory goods.** One Turned Shaft makes one Hilt, one Short Shaft or one Long Shaft. A Bound Tool makes them and works modifiers into them, at Standard. Hands are needed for more than Standard, and for joining the two components into a weapon ([M_Assembly](../Crafting/M_Assembly.md)).

### Hands and Helpers

13. **Loading and unloading a station are instant interactions; working it is a continuous one.** A second player at a station speeds it up where the station allows it.
14. **Half of the stations work alone.** All Stands, all Circles and the slow Makers (kiln, vat, casting bed, alembic, garden, snare, font) start by themselves once everything lies on them and need nobody. The others are pumped, struck, stirred, wound or blown, and stand still without hands. Which is which: [Processing › Stations](../../06_Balancing/Processing.md#stations). The one exception among the Stands is the Spirit Stand, which wants hands for a Core and for a modifier.
15. **Only hands make a part better than Standard.** A player at a station can play its timing and reach Masterwork or Flawless ([M_Processing_Mini_Game](M_Processing_Mini_Game.md)).
16. **A Bound Tool works a station that wants hands.** It is a Forged Head with a spirit bound into it at the Spirit Stand. A player puts it onto a station, where it stays until somebody takes it off. It works at half the pace of a player, and what it makes is always Standard. A player can take the work over at any time. It is what the rune engines of the [Void Factory prototype](../../../Development_Phases/Prototype_Void_Factory.md) become.
17. **An imp carries between stations.** A Bound Tool does no carrying, and an imp works no station ([M_Material_Transport](M_Material_Transport.md)).

## Player Input

Load and unload: [M_Instant_Interaction](../Interaction/M_Instant_Interaction.md). Work: [M_Continuous_Interaction](../Interaction/M_Continuous_Interaction.md).

## Tunable Parameters

Values: [Processing › Stations](../../06_Balancing/Processing.md#stations)

| Parameter | Meaning |
| --- | --- |
| Duration | How long one job of a station takes |
| Max helpers | How many players can work a station together |
| Ratio and loss | How many units of each input a recipe takes ([_Item_List › Materials](../../03_Entities/Items/_Item_List.md#materials)) |
| Leftover tray | How many leftovers fit beside a station |
| Pace of a Bound Tool | Compared with a player |

## UI

- [UI_Interaction_Prompt](../../05_UI/Hud/UI_Interaction_Prompt.md), [UI_Station_Output](../../05_UI/Screens/UI_Station_Output.md): choosing what a station makes.

## Dependencies

- Inputs from [M_Harvesting](../Exploration/M_Harvesting.md), mob drops ([_Mob_Roster](../../03_Entities/Mobs/_Mob_Roster.md)) and [M_Harvest_Rigs](../Exploration/M_Harvest_Rigs.md).
- [M_Material_States](M_Material_States.md): what a state and a condition ask of a chain.
- [M_Material_Transport](M_Material_Transport.md): how a material gets from one station to the next.
- [M_Operations](M_Operations.md): what a station can do to a material.

## Used By

- [F02_Weapon_Crafting](../../01_Features/F02_Weapon_Crafting.md)

## Open Questions

- Where every raw comes from in the end ([_Item_List › Gaps](../../03_Entities/Items/_Item_List.md#gaps)).
- Keen, Slayer and Layered are made from metals that also make Blades. Cast Steel worked into a Cast Steel Blade is allowed for now; if it confuses, those three modifiers need other materials.
