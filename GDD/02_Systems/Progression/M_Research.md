---
id: M_Research
type: mechanic
system: Progression
status: Draft
---

# Research (Technology Tree)

> **System:** [_Progression_System](_Progression_System.md) · **Technical:** [_Progression_Module › Research](../../../Technical_Design/Progression/_Progression_Module.md#research)

## Summary

The team unlocks stations and weapon modifiers one by one in a technology tree of eight tiers. Research is paid with weapons the team makes, not with gold.

## Rules

![Technology tree](Technology_Tree.png)

1. **Eight tiers.** Each tier brings new raw materials, new stations, new works for stations the team already has, and three weapon modifiers. Every tier but the last also brings a new state or condition of matter to handle.

   | Tier | New states | New conditions | New raws | New stations | New works for old stations | Modifiers |
   | --- | --- | --- | --- | --- | --- | --- |
   | **I · Fire and Iron** | Solid, Flame | Hot | Iron Ore, Bog Oak, Ironwood | Cinder Kiln, Emberheart Forge, Ember Stand, Rune Anvil, Carving Spindle | — | Heavy, ★ Pierce, Long |
   | **II · Hide and Glue** | Paste, Essence | — | Thorned Pelt, Bark, Verdant Essence Core | Bramble Vat, Whirling Cauldron, Essence Extractor, Drawing Eye, Rivet Stamp, Spirit Stand | — | Swift, Impact, ★ Forked |
   | **III · Crucible and Powder** | Molten, Powder | — | Brimstone, Obsidian, Ash Wood | Mingling Crucible, Casting Bed, Grinding Maw | — | Keen, Burn, ★ Burst |
   | **IV · Still and Bath** | Liquid | — | Salamander Essence Core | Essence Alembic, Sky Stand, Quenching Font, Shadow Stand | Whirling Cauldron: Maelstrom Draught | ★ Ring, Hard, Hex |
   | **V · Charge and Crystal** | — | Charged | Quartz, Star Metal, Ebony | Crystal Garden, Filament Loom, Prism Stand, Transmutation Circle | Sky Stand: storm light (Charged Shard). Mingling Crucible: Star-steel | Shock, ★ Seeking, Slayer |
   | **VI · Mist and Glass** | Vapour | — | Smoke | Smoke Snare, Rune Scriber, Sand Hearth | Whirling Cauldron: Smoke Ink. Sky Stand: dawn light (Blessed Steel) | ★ Chain, Focused, Quell |
   | **VII · Ice** | — | Cold, Sealed | Glacial Ice-Ore, Wraith Essence Core, Willow | Frost Stand, Ward Stand, Mirror Circle, Thaw Font | Whirling Cauldron: Frost Draught | Broad, ★ Echo, Chill |
   | **VIII · Rot and Renewal** | — | — | Void Essence Core, Sap, Rejected Weapon | Slime Vat, Twining Forge, Hourglass Stand | Transmutation Circle: Reborn Ingot. Shadow Stand: Spent Shard | Layered, ★ Hunger, Sunder |

2. **One research, one unlock.** A research unlocks one station with the works of its own tier, one new work for a station, or one weapon modifier. A new work is one more material that a station of an earlier tier can make; it cannot be researched before its station. A modifier group never unlocks as a whole. The vessels and stores of a state come with the first station that makes it ([M_Material_Storage](../Processing/M_Material_Storage.md#stores)).
3. **Paid in weapons.** A research is paid with pattern weapons delivered to the Armoury ([below](#the-armoury)). Gold buys no research and no tier.
4. **A pattern weapon proves the tier before.** For a research of Tier I or II it is any sword. From Tier III on it is any weapon that carries at least one modifier of the tier before the research's tier: a Tier III research takes weapons with Swift, Impact or Forked. So a tier cannot be paid without having made something of the last one.
5. **What a tier is to the team:**
   - A tier is **open** when the team can pay for it. Tiers I and II are open from the start, any other as soon as one modifier of the tier before is researched.
   - A tier is **reached** when one of its researches is done. Tier I is reached from the start.
   - A tier is **complete** when all its researches are done.

   Within an open tier the researches have no order, and nobody has to complete a tier to go on.
6. **The start of a campaign.** The five stations of Tier I and the Assembly Bench are researched and stand in the hall. No modifier is researched, so the first thing a team can do with a spare sword is to choose between Heavy, Pierce and Long.
7. **Nothing comes from a later tier.** A material is made only from raws, leftovers and materials of its own tier or an earlier one. A modifier takes at least one material of its own tier, so it cannot be had earlier.
8. **Old materials stay in use.** Every material goes into a later material or into a modifier ([_Item_List › Materials](../../03_Entities/Items/_Item_List.md#materials)). Old stations stay in use as well: five of them learn eight new works in Tiers IV to VIII, so the Whirling Cauldron of Tier II is still being taught in Tier VII.
9. **Swords first, then wands and staves.** Tier I makes the Blade and the Hilt, so the team can make swords from the start. The Core comes with the Essence Extractor and the Spirit Stand of Tier II, and with it wands and staves ([M_Material_Processing › Components](../Processing/M_Material_Processing.md#components)).
10. **Better stock for the same parts.** Later tiers bring new metals for Blades, new essences for Cores and new timbers for Hilts and shafts ([M_Material_Processing › Components](../Processing/M_Material_Processing.md#components)). None is a research of its own: a new stock can be worked as soon as the team can make or gather it, and the Essence Extractor takes every essence core from the start. So a tier is also a reason to rebuild the first lines, not only to add to them.
11. **Every tier is worth unlocking.** A tier unlocks three modifiers, each from a different group, so each of the four groups has six. One of the three, marked ★, changes how the weapon plays and not only its numbers. No tier unlocks two modifiers that multiply each other's targets.

What each station does: [_Prop_List › Stations of the Technology Tree](../../03_Entities/Props/_Prop_List.md#stations-of-the-technology-tree). What each modifier is made from: [M_Weapon_Modifiers](../Crafting/M_Weapon_Modifiers.md).

### What the Workshop Tiers Gated

The three workshop tiers ([M_Workshop_Tiers](M_Workshop_Tiers.md)) are cut. What they gated moves as follows.

| Gate | Was | Now |
| --- | --- | --- |
| Stations | A workshop tier | The station's own research |
| Magic Doors for sale | A workshop tier | The door's tier is open: the one that first needs the realm's raws ([Progression › Doors](../../06_Balancing/Progression.md#doors)) |
| Tower of Void Rooms | An upgrade | The research of the Spirit Stand, which makes the first imps. The first void room comes with it, with two pixies; every further room is bought with gold |
| Crucible Hall | An upgrade | The first station of Tier VIII: when it is researched, the broken tip drifts back to the horn |
| Client archetypes | A workshop tier | Reputation ([Orders › Client Archetypes](../../06_Balancing/Orders.md#client-archetypes)) |
| Apex Arena gates | The top workshop tier | A complete tier for each realm: III for the [E_Verdant_Elder](../../03_Entities/Mobs/Apex_Guardians/E_Verdant_Elder/E_Verdant_Elder.md), V for the [E_Pyroclastic_Apex](../../03_Entities/Mobs/Apex_Guardians/E_Pyroclastic_Apex/E_Pyroclastic_Apex.md), VI for the [E_Astral_Sovereign](../../03_Entities/Mobs/Apex_Guardians/E_Astral_Sovereign/E_Astral_Sovereign.md), VIII for the [E_Frost_Wyrm](../../03_Entities/Mobs/Apex_Guardians/E_Frost_Wyrm/E_Frost_Wyrm.md) |
| Goods of the Void Merchant | The current workshop tier or below | The tiers the team has reached ([M_Void_Merchant](M_Void_Merchant.md)) |
| The forging ritual | The top workshop tier | Nothing but the four catalysts, and the way to the Crucible ([M_Forging_Ritual](../Endgame/M_Forging_Ritual.md)) |

### The Armoury

1. **The Armoury is a wall.** Eight racks, one for each tier, line the north-east wall of the Workshop Hall. A lectern before them holds the technology tree.
2. **Choosing.** At the lectern a player chooses what the team researches next, among all researches of the open tiers. Any player may change the choice at any time. Points already paid stay with a research and wait for it.
3. **Delivering.** A player brings a finished weapon to the racks in the backpack (instant interaction). The racks take the first weapon in the backpack that is a pattern weapon for the chosen research: it is hung up and pays its points. If the backpack holds none, the player learns why and keeps what they have.
4. **Quality counts.** The better a pattern weapon is made, the more points it is worth; a Crude one is worth nothing and is refused. One Flawless weapon does the work of four from the factory, so hands and factories compete for the same goal.
5. **Points beyond the cost are lost.** The last weapon of a research may as well be a plain one.
6. **What is delivered hangs there for good.** Every weapon stays on the rack of the tier it paid for, with its name and the name of the player who delivered it, and cannot be taken back. A rack has exactly as many places as its tier costs points, so it is only ever full when every weapon on it was a Standard one. The collection is the Armotheca.
7. **Costs** grow with the tier. A station costs more than a modifier, and a ★ modifier more than a plain one. A new work costs as much as a plain modifier: nothing new is built for it.

## Tunable Parameters

Values: [Progression › Research](../../06_Balancing/Progression.md#research)

| Parameter | Meaning |
| --- | --- |
| Points per weapon | What a pattern weapon is worth, by Quality tier |
| Research cost | Points per research, by tier and kind |

## Edge Cases

- **Two players deliver the last weapon at once:** the first pays, the second keeps theirs.
- **A treatment that has faded** does not make a pattern weapon any more; a Basic or Shape modifier always does.
- **The starter sword** is Crude and is refused.
- **Everything of the open tiers is researched:** the lectern says what opens the next tier.

## UI

- [UI_Technology_Tree](../../05_UI/Screens/UI_Technology_Tree.md): the tree, costs and progress.
- [UI_Interaction_Prompt](../../05_UI/Hud/UI_Interaction_Prompt.md): why a weapon is refused.

## Dependencies

- [M_Material_Processing](../Processing/M_Material_Processing.md): the stations and what they make.
- [M_Weapon_Modifiers](../Crafting/M_Weapon_Modifiers.md): the modifiers a research unlocks.
- [M_Assembly](../Crafting/M_Assembly.md): pattern weapons are made like any weapon.

## Used By

- [F05_Shop_Progression](../../01_Features/F05_Shop_Progression.md), [F02_Weapon_Crafting](../../01_Features/F02_Weapon_Crafting.md)

## Open Questions

- Tier VI brings no raw of its own: its Smoke is left by the fires of Tier I. Is that enough to make the tier feel new?
- The Uber-Weapon stands outside the tree. Should the tree end in it, as a ninth tier?
- The racks take the first pattern weapon in the backpack, and what hangs there cannot be taken back. Should the player confirm which weapon is given, so that a weapon meant for an order is not lost?
