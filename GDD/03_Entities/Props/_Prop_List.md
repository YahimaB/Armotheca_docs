---
id: _Prop_List
type: roster
status: Draft
---

# Prop List

> **Overview:** [Glossary](../../00_Overview/Glossary.md) · **Balancing:** [Exploration › Nodes](../../06_Balancing/Exploration.md#nodes)

## Overview

World objects players interact with. Props are reused across locations, so behaviour lives here and each location lists which props it contains.

- `Interactive/`: doors, portals, chutes, the mailbox, the merchant.
- `Workstations/`: the assembly bench, the Great Crucible and the stations cut on 2026-12-27. Look and modeling requirements: [L00_Props › Workstations](../../../Art_Direction/02_Locations/L00_Workshop/L00_Props.md#workstations).
- The 42 stations of the technology tree have no docs of their own yet; they are listed in [Stations of the Technology Tree](#stations-of-the-technology-tree). Their look: [L00_Props › Stations of the Technology Tree](../../../Art_Direction/02_Locations/L00_Workshop/L00_Props.md#stations-of-the-technology-tree).
- `Resource_Nodes/`: harvestable nodes in realms. Look and modeling requirements: [Realm Props › Resource Nodes](../../../Art_Direction/01_Shared/Realm_Props.md#resource-nodes).

## Roster

| ID | Name | Group | Appears In | Status |
| --- | --- | --- | --- | --- |
| [E_Magic_Door](Interactive/E_Magic_Door/E_Magic_Door.md) | Magic Door | Interactive | Workshop | Draft |
| [E_Exit_Portal](Interactive/E_Exit_Portal/E_Exit_Portal.md) | Exit Portal | Interactive | Every realm (Entry) | Draft |
| [E_Aether_Chute](Interactive/E_Aether_Chute/E_Aether_Chute.md) | Aether Drop-Chute | Interactive | Every realm (Entry) → workshop basket | Draft |
| [E_Mailbox_Nexus](Interactive/E_Mailbox_Nexus/E_Mailbox_Nexus.md) | Mailbox Nexus | Interactive | Workshop | Draft |
| [E_Void_Merchant](Interactive/E_Void_Merchant/E_Void_Merchant.md) | Void Merchant | Interactive | Workshop | Draft |
| [E_Smelting_Forge](Workstations/E_Smelting_Forge/E_Smelting_Forge.md) | Smelting Forge | Workstations | White-block build only | Cut |
| [E_Anvil](Workstations/E_Anvil/E_Anvil.md) | Anvil | Workstations | White-block build only | Cut |
| [E_Quenching_Basin](Workstations/E_Quenching_Basin/E_Quenching_Basin.md) | Quenching Basin | Workstations | White-block build only | Cut |
| [E_Woodworking_Lathe](Workstations/E_Woodworking_Lathe/E_Woodworking_Lathe.md) | Woodworking Lathe | Workstations | White-block build only | Cut |
| [E_Carving_Bench](Workstations/E_Carving_Bench/E_Carving_Bench.md) | Carving Bench | Workstations | White-block build only | Cut |
| [E_Arcane_Extractor](Workstations/E_Arcane_Extractor/E_Arcane_Extractor.md) | Arcane Extractor | Workstations | White-block build only | Cut |
| [E_Purity_Distiller](Workstations/E_Purity_Distiller/E_Purity_Distiller.md) | Purity Distiller | Workstations | White-block build only | Cut |
| [E_Assembly_Bench](Workstations/E_Assembly_Bench/E_Assembly_Bench.md) | Assembly Bench | Workstations | Workshop | Draft |
| [E_Great_Crucible](Workstations/E_Great_Crucible/E_Great_Crucible.md) | The Great Crucible | Workstations | Workshop, Crucible Hall | Draft |
| [E_Mineral_Vein](Resource_Nodes/E_Mineral_Vein/E_Mineral_Vein.md) | Mineral Vein | Resource Nodes | Realms | Draft |
| [E_Arcane_Flora](Resource_Nodes/E_Arcane_Flora/E_Arcane_Flora.md) | Arcane Flora | Resource Nodes | Realms | Draft |

## Stations of the Technology Tree

The stations the team researches ([M_Research](../../02_Systems/Progression/M_Research.md)), in the order of the tree. What the four kinds are: [M_Resource_Processing › Station Kinds](../../02_Systems/Processing/M_Resource_Processing.md#station-kinds). What each product is made from: [_Item_List › Materials](../Items/_Item_List.md#materials). The Rune Anvil, the Carving Spindle and the Spirit Stand also make the weapon's components and work modifiers into them ([M_Resource_Processing › Components](../../02_Systems/Processing/M_Resource_Processing.md#components)). None has a doc of its own yet. Duration, work and fire of each: [Processing › Stations](../../06_Balancing/Processing.md#stations).

A station's ID in code and in asset names is its name in PascalCase without spaces: `CinderKiln`, `EmberheartForge`. The same rule gives a material its ID: `CastSteel`, `StarSteel`, `GlacialIceOre`.

| Station | Kind | Tier | What it does | Makes |
| --- | --- | --- | --- | --- |
| Cinder Kiln | Maker | I | Burns Bog Oak down to charcoal | Charcoal |
| Emberheart Forge | Maker | I | A living coal smelts ore | Iron Ingot |
| Ember Stand | Stand | I | Makes what lies on it Hot | Glowing Ingot |
| Rune Anvil | Maker | I | Hammers Hot metal into shape | Forged Head, Blade |
| Carving Spindle | Maker | I | Spins timber into shafts | Turned Shaft, Hilt, Short Shaft, Long Shaft |
| Bramble Vat | Maker | II | Bark liquor turns pelt to leather | Leather |
| Binding Cauldron | Mixer | II | Boils scraps and bark into glue | Hide Glue |
| Drawing Eye | Maker | II | Pulls Hot iron through a rune eye | Wire |
| Rivet Stamp | Maker | II | Stamps wire into rivets | Rivets, Harvest Rig |
| Spirit Stand | Stand | II | Binds a spirit into what lies on it | Bound Tool, Core |
| Mingling Crucible | Mixer | III | Melts metals together by ratio | Molten Steel |
| Casting Bed | Maker | III | Molten metal sets in rune moulds | Cast Steel |
| Grinding Maw | Maker | III | A stone maw chews rock to powder | Flux, Brimstone Powder |
| Powder Mortar | Mixer | III | Mixes powders by recipe | Blasting Powder |
| Essence Alembic | Maker | IV | Boils mob drops into essence | Essence |
| Whirling Cauldron | Mixer | IV | Stirs liquids into a draught | Maelstrom Draught |
| Moon Stand | Stand | IV | Moonlight makes a thing Pure | Moonwater |
| Quenching Font | Mixer | IV | A Hot part takes the bath's nature | Quenched Steel |
| Blight Stand | Stand | IV | Steeps a thing in the taint the Moon Stand left | Blighted Steel |
| Hex Stand | Stand | IV | Curses what lies on it | Hexed Steel |
| Crystal Garden | Maker | V | Seed shards grow in essence | Shard |
| Storm Stand | Stand | V | Calls lightning into a thing | Charged Shard |
| Filament Loom | Maker | V | Winds wire around quartz | Filament |
| Prism Stand | Stand | V | Tunes a thing to one Element | Attuned Shard |
| Transmutation Circle | Circle | V | Turns one material into another | Quicksilver |
| Star Crucible | Mixer | V | Melts steel with fallen stars | Star-steel |
| Wisp Snare | Maker | VI | Binds smoke before it drifts off | Smoke Wisp |
| Ink Cauldron | Mixer | VI | Stirs a wisp into essence | Wisp Ink |
| Rune Scriber | Maker | VI | An enchanted quill inks runes | Wisp Rune |
| Sand Hearth | Maker | VI | Melts powder into glass | Lens |
| Dawn Stand | Stand | VI | Light of the open sky makes a thing Blessed | Blessed Steel |
| Frost Stand | Stand | VII | Freezes what lies on it | Rimed Steel, Frozen Shard |
| Ward Stand | Stand | VII | Seals a thing: its condition stops fading | Warded Shard |
| Mirror Circle | Circle | VII | Turns one thing into a matched pair | Twin Shards |
| Thaw Font | Maker | VII | Melts Ice-Ore, drop by drop | Meltwater |
| Winter Cauldron | Mixer | VII | Stirs cold into a draught | Frost Draught |
| Slime Vat | Maker | VIII | A living slime eats old weapons | Scrap |
| Ouroboros Circle | Circle | VIII | Turns a made thing back to stock | Reborn Ingot |
| Twining Forge | Mixer | VIII | Folds metals, layer on layer | Layered Billet |
| Bloom Stand | Stand | VIII | Wakes life in what lies on it | Living Graft |
| Hollow Stand | Stand | VIII | Drains a thing and keeps what it held | Spent Shard |
| Hourglass Stand | Stand | VIII | A year passes in a minute on it | Aged Vitriol |

## Gaps

Mentioned in the design or in the build, but without a doc yet:

- Storage crate (workshop backpack drop-off, [M_Carry_Model](../../02_Systems/Interaction/M_Carry_Model.md)); shelves, one per item, in the build.
- Weapon Rack (keeps finished weapons), Void Bin (destroys items) and Training Dummy (in the build only; since weapons no longer attack in the workshop it stands in the test arena, not in the hall).
- Receiving baskets for the Aether Chute and for rigs, one beside each door. A basket keeps raws as a stock that players take out into the backpack; anything else lies in it as an item.
- Catalyst display pedestal ([E_Primordial_Catalyst](../Items/Catalysts/E_Primordial_Catalyst/E_Primordial_Catalyst.md)).
- Upgrade ledger of the cut workshop tiers, in the build only ([M_Workshop_Tiers](../../02_Systems/Progression/M_Workshop_Tiers.md)). The lectern of the Armoury takes its place.
- The Armoury: eight racks on the north-east wall of the Workshop Hall, one for each tier, and the lectern with the technology tree before them ([M_Research](../../02_Systems/Progression/M_Research.md#the-armoury)).
- Harvest Rig ([M_Harvest_Rigs](../../02_Systems/Exploration/M_Harvest_Rigs.md)).
- What moves and keeps the states of matter ([M_Material_Transport](../../02_Systems/Processing/M_Material_Transport.md)). Vessels, seen only while they are full: Ember Pot, Pot, Ladle, Sack, Phial, Jar. Links: Channel, Hopper, Pipe. Stores, all two cells wide and one deep: Raw Shelf, Rack, Lidded Pot, Bin, Tank.
- Imp: carries between stations in a void room. Its rules are in [M_Material_Transport](../../02_Systems/Processing/M_Material_Transport.md) and the [Void Factory prototype](../../../Development_Phases/Prototype_Void_Factory.md#imps).
- Grand Assembly Bench and high-speed lathe used by the ritual ([M_Forging_Ritual](../../02_Systems/Endgame/M_Forging_Ritual.md)).
- Runed Mallet and tongs (tools used at stations).
- Rune Lift: a see-through rune platform that fills the open middle of the Tower of Void Rooms and is the only way between its levels; it fades when left empty and comes back when a player walks up to a walkway edge ([L00_Workshop](../../04_Locations/L00_Workshop/L00_Workshop.md)).
- Void-room doors in the Tower of Void Rooms ([Prototype: Void Factory](../../../Development_Phases/Prototype_Void_Factory.md#void-room)).
