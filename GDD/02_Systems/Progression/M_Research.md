---
id: M_Research
type: mechanic
system: Progression
status: Draft
---

# Research (Technology Tree)

> **System:** [_Progression_System](_Progression_System.md) · **Technical:** [_Progression_Module › Research](../../../Technical_Design/Progression/_Progression_Module.md#research), [The Armoury](../../../Technical_Design/Progression/_Progression_Module.md#the-armoury)

## Summary

The team unlocks stations and weapon modifiers one by one in a technology tree of eight tiers. Research is paid with weapons the team makes, not with gold.

**Contents:** [The Tree](#the-tree) · [What a Research Unlocks](#what-a-research-unlocks) · [Tiers](#tiers) · [Pattern Weapons](#pattern-weapons) · [The Armoury](#the-armoury) · [What the Tree Is Built By](#what-the-tree-is-built-by)

## The Tree

![Technology tree](Technology_Tree.png)

Each tier brings new raw materials, new stations, new works for stations the team already has, and three weapon modifiers. Every tier but the last also brings a new state or condition of matter to handle. ★ marks a modifier that changes how the weapon plays ([M_Weapon_Modifiers › The Modifiers](../Crafting/M_Weapon_Modifiers.md#the-modifiers)).

"In the game" says which tiers can be researched on this branch. The others wait ([Waits for Later Steps](#waits-for-later-steps)).

| Tier | New states | New conditions | New raws | New stations | New works for old stations | Modifiers | In the game |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **I · Fire and Iron** | Solid, Flame | Hot | Iron Ore, Bog Oak, Ironwood | Cinder Kiln, Emberheart Forge, Ember Stand, Rune Anvil, Carving Spindle |  | Heavy, ★ Pierce, Long | Yes |
| **II · Hide and Glue** | Paste, Essence |  | Thorned Pelt, Bark, Verdant Essence Core | Bramble Vat, Whirling Cauldron, Essence Extractor, Drawing Eye, Rivet Stamp, Spirit Stand |  | Swift, Impact, ★ Forked | Yes |
| **III · Crucible and Powder** | Molten, Powder |  | Brimstone, Obsidian, Ash Wood | Mingling Crucible, Casting Bed, Grinding Maw |  | Keen, Burn, ★ Burst | Yes |
| **IV · Still and Bath** | Liquid |  | Salamander Essence Core | Essence Alembic, Sky Stand, Quenching Font, Shadow Stand | Whirling Cauldron: Maelstrom Draught | ★ Ring, Hard, Hex |  |
| **V · Charge and Crystal** |  | Charged | Quartz, Star Metal, Ebony | Crystal Garden, Filament Loom, Prism Stand, Transmutation Circle | Sky Stand: storm light (Charged Shard). Mingling Crucible: Star-steel | Shock, ★ Seeking, Slayer |  |
| **VI · Mist and Glass** | Vapour |  |  | Smoke Snare, Rune Scriber, Sand Hearth | Whirling Cauldron: Smoke Ink. Sky Stand: dawn light (Blessed Steel) | ★ Chain, Focused, Quell |  |
| **VII · Ice** |  | Cold, Sealed | Glacial Ice-Ore, Wraith Essence Core, Willow | Frost Stand, Ward Stand, Mirror Circle, Thaw Font | Whirling Cauldron: Frost Draught | Broad, ★ Echo, Chill |  |
| **VIII · Rot and Renewal** |  |  | Void Essence Core, Sap | Slime Vat, Twining Forge, Hourglass Stand | Transmutation Circle: Reborn Ingot. Shadow Stand: Spent Shard | Layered, ★ Hunger, Sunder |  |

Tier VI has no raw of its own: its Smoke is left by the fires of Tier I. Tier VIII also works up weapons the team no longer wants.

## What a Research Unlocks

- **One research, one unlock:** a station with the works of its own tier, a new work for a station the team has, or a weapon modifier.
- **A station can be built** once it is researched ([M_Station_Building › What Can Be Built](../Building/M_Station_Building.md#what-can-be-built)). The storages of a state come with the first station that makes it ([M_Material_Storage › Where They Come From](../Inventory/M_Material_Storage.md#where-they-come-from)).
- **A new work** is one more material that a station of an earlier tier can make. It cannot be researched before its station.
- **A modifier can be worked in** once it is researched. Until then the stations do not take its material for it ([M_Weapon_Modifiers › Working One In](../Crafting/M_Weapon_Modifiers.md#working-one-in)).
- **What is not researched is asked for by nobody:** letters name only what the team can make ([M_Commission_Criteria](../Orders/M_Commission_Criteria.md#only-what-the-team-can-make)), and the merchant sells only the raws of reached tiers ([M_Void_Merchant](M_Void_Merchant.md)).

### The Start of a Workshop

The five stations of Tier I are researched from the start and stand on the floor ([M_Station_Building › The Start](../Building/M_Station_Building.md#the-start)). No modifier is. So the first thing a team does with a spare sword is to choose between Heavy, Pierce and Long.

## Tiers

- **A tier is open** when the team can pay for its researches. Tiers I and II are open from the start, any other as soon as one modifier of the tier before is researched.
- **A tier is reached** when one of its researches is done. Tier I is reached from the start.
- **A tier is complete** when all its researches are done.

A tier that is not in the game yet never opens.

Within an open tier the researches have no order, but for a new work, which needs its station. Nobody has to complete a tier to go on.

## Pattern Weapons

A research is paid with pattern weapons. Gold buys no research and no tier.

- **A pattern weapon proves the tier before.** For a research of Tier I or II it is any sword. From Tier III on it is any weapon that carries at least one modifier of the tier before the research's tier: a Tier III research takes weapons with Swift, Impact or Forked. So a tier cannot be paid without having made something of the last one.
- **Quality counts.** The better a pattern weapon is made, the more points it is worth. A Crude one is worth nothing and is refused.
- **Each research has its cost in points.** Costs grow with the tier. A station costs more than a modifier, and a ★ modifier more than a plain one. A new work costs as much as a plain modifier: nothing new is built for it.
- **Points beyond the cost are lost.** The last weapon of a research may as well be a plain one.

## The Armoury

The Armoury is where the team researches: a lectern with the technology tree, and behind it one rack for each tier. It stands in the workshop from the start and cannot be moved.

### Choosing

- **The team researches one thing at a time.** At the lectern a player chooses it among all researches of the open tiers.
- **Any player may change the choice at any time.** Points already paid stay with a research and wait for it.
- **When a research is done, none is chosen** until a player picks the next one.

### Giving a Weapon

- **The player picks the weapon** in the window of the lectern, among those in the backpack ([UI_Technology_Tree](../../05_UI/Screens/UI_Technology_Tree.md)). A weapon in a weapon slot is the player's own and is not offered, as at the mailbox ([M_Letter_Flow › Sending a Weapon](../Orders/M_Letter_Flow.md#sending-a-weapon)).
- **The window says beforehand what it is worth,** or why it does not count. Unlike a client the lectern keeps what it is given, so nobody should have to guess.
- **What is given hangs there for good.** Every weapon stays on the rack of the tier it paid for, and cannot be taken back. Who gave it is told at its research in the window. A rack has as many places as its tier costs points, so it is only ever full when every weapon on it was a Standard one. The collection is the Armotheca.

## What the Tree Is Built By

What the content of every tier, also of those that are not in the game yet, keeps to.

- **Nothing comes from a later tier.** A material is made only from raws, leftovers and materials of its own tier or an earlier one. A modifier takes at least one material of its own tier, so it cannot be had earlier.
- **Old materials stay in use.** Every material goes into a later material or into a modifier ([_Item_List › Materials](../../03_Entities/Items/_Item_List.md#materials)). Old stations do too: five of them learn eight new works in Tiers IV to VIII.
- **Swords first, then wands and staves.** Tier I makes the Blade and the Hilt. The Core comes with the Essence Extractor, the Drawing Eye and the Spirit Stand of Tier II, and with it wands and staves ([_Item_List › Components](../../03_Entities/Items/_Item_List.md#components)).
- **Better stock for the same parts.** Later tiers bring new metals, essences and timbers. None is a research of its own: a new stock can be worked as soon as the team can make or buy it. So a tier is also a reason to rebuild the first lines, not only to add to them.
- **Every tier is worth unlocking.** Its three modifiers are each from a different group, so each of the four groups has six in the end. No tier unlocks two modifiers that multiply each other's targets.

## Tunable Parameters

Values: [Progression › Research](../../06_Balancing/Progression.md#research)

| Parameter | Meaning |
| --- | --- |
| Points of a weapon | What a pattern weapon is worth, by Quality tier |
| Cost | Points for each research, by tier and kind |

## Edge Cases

- **Two players give the last weapon at the same moment:** the first one pays, the second keeps theirs.
- **Another player changes the choice while a player is about to give a weapon:** nothing is given. A weapon pays only for the research its player saw as chosen.
- **Everything of the open tiers is researched:** the lectern says what opens the next tier, or that the tree goes no further yet.

## Feedback

- **Everybody hears** what the team researches next, what was given and that a research is done ([UI_Messages](../../05_UI/Hud/UI_Messages.md)).
- **From afar** the lectern shows the chosen research and how far it is ([UI_Lectern_Marker](../../05_UI/World/UI_Lectern_Marker.md)).

## UI

- [UI_Technology_Tree](../../05_UI/Screens/UI_Technology_Tree.md), [UI_Lectern_Marker](../../05_UI/World/UI_Lectern_Marker.md), [UI_Messages](../../05_UI/Hud/UI_Messages.md)

## Dependencies

- [M_Material_Processing](../Processing/M_Material_Processing.md): the stations and what they make.
- [M_Weapon_Modifiers](../Crafting/M_Weapon_Modifiers.md): the modifiers a research unlocks.
- [M_Quality](../Crafting/M_Quality.md): the Quality tiers that say what a weapon is worth.

## Used By

- [F05_Shop_Progression](../../01_Features/F05_Shop_Progression.md), [F02_Weapon_Crafting](../../01_Features/F02_Weapon_Crafting.md)
- [M_Station_Building](../Building/M_Station_Building.md), [M_Commission_Criteria](../Orders/M_Commission_Criteria.md), [M_Void_Merchant](M_Void_Merchant.md): what is researched, and which tiers are reached.

## Waits for Later Steps

What the design of research holds on `master` and this branch does not have yet ([Rebuild_Plan](../../../Development_Phases/Rebuild_Plan.md#the-order)).

- **Tiers IV to VIII:** each with its stations. Stations and works of these tiers that are in the game already (the Transmutation Circle, Star-steel) and Slayer cannot be researched before that.
- **What else a tier opens:** Magic Doors, the void rooms and the Apex Arenas with Exploration, the Crucible Hall with Endgame. On `master` it is the table "What the Workshop Tiers Gated".
- **A treatment that has faded** does not make a pattern weapon any more; a Basic or Shape modifier always does. With Exploration, which brings the fading.

## Open Questions

- Tier VI brings no raw of its own. Is that enough to make the tier feel new?
- The Uber-Weapon stands outside the tree. Should the tree end in it, as a ninth tier?
