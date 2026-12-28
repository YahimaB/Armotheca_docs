---
id: Tech_Tree_Data
type: topic
module: Processing
status: Draft
---

# Tech Tree Data

> **Module:** [_Processing_Module](_Processing_Module.md) · **Design:** [M_Research](../../GDD/02_Systems/Progression/M_Research.md) · [_Item_List › Materials](../../GDD/03_Entities/Items/_Item_List.md#materials) · [_Prop_List › Stations](../../GDD/03_Entities/Props/_Prop_List.md#stations-of-the-technology-tree) · [M_Weapon_Modifiers](../../GDD/02_Systems/Crafting/M_Weapon_Modifiers.md)

**Contents:** [Problem](#problem) · [Technical Specifications](#technical-specifications) · [Architecture & Implementation Approaches](#architecture--implementation-approaches) · [IDs](#ids) · [Forms](#forms) · [The Table](#the-table) · [What Is Generated](#what-is-generated) · [Testing Notes](#testing-notes)

## Problem

The technology tree is 31 stations, about 70 materials, 24 modifiers, 63 researches and more than 60 recipes that all refer to each other. They have to become definition assets of five modules, prefabs, texts and test scenes, and stay in step with the GDD and with the picture of the tree.

## Technical Specifications

- **One source in the project:** `Scripts/Editor/Greybox/TechTree.cs`, a static class with nothing but tables. It mirrors `Armoury_Tech_Tree_src/tech_tree.py` and the GDD tables, row by row and in the same order.
- **Nothing is typed twice.** Assets, prefabs, English names, the hall's first layout and the test labs ([Test_Labs](../Automation/Test_Labs.md)) are derived from the table by the greybox generator.
- **Not built yet:** the merge of 2026-12-29. The design has 31 stations and eight new works that are researches of their own; `TechTree.cs` and everything generated from it still hold the 42 stations of before ([build plan](../../Development_Phases/Build_Plan_Factory_And_Combat.md#left-for-later)). This document describes the table after the merge.
- **Runtime code never sees the table.** It reads the generated definitions through `ItemCatalog`, `CraftingCatalog`, `StationCatalog` and `ResearchCatalog`.

## Architecture & Implementation Approaches

### Selected: Approach B — One table in C#, expanded by the greybox generator

**Key statements**
- `TechTree` holds the rows as arrays of small records. `GreyboxTree` turns them into assets with the `Asset` / `Set` helpers of `GreyboxTools`, as `GreyboxData` does today.
- `GreyboxTree` runs inside **Armotheca › Generate › Rebuild Greybox**, before prefabs and scenes.
- Values (durations, prices, damage) stand in the rows too, copied from the balancing sheets, with the sheet named in a comment above each table.
- An asset whose row is gone is deleted by the generator, so a renamed station leaves nothing behind.

**Key decisions**
- The recipes are a graph; a compiler and a content test catch a wrong ID, a hand-made asset does not.
- The generator already owns every data asset of the build.
- The two later sources of truth, the GDD tables and the Python file for the picture, can be compared with one file line by line.

### Rejected

- **Approach A — Assets made by hand in the Editor:** about 250 assets with cross-references, and no way to review a change to a recipe.
- **Approach C — Import `tech_tree.py` or a JSON export at build time:** a second toolchain in the Unity project, and that file has no durations, prices or prefab data.

## IDs

An ID is the English name in PascalCase without spaces, hyphens and apostrophes. It is the identity part of the asset name, the key in saves and the key of the text.

| Kind | Examples | Note |
| --- | --- | --- |
| Station | `CinderKiln`, `EmberheartForge`, `SkyStand` | Also the folder and model name ([Station Visuals](_Processing_Module.md#station-visuals)) |
| Raw, leftover, material | `IronOre`, `GlacialIceOre`, `StarMetal`, `Slag`, `CastSteel`, `StarSteel` | The build's `GlacialOre` becomes `GlacialIceOre` |
| Stock | The item ID of what the component is made from: `IronIngot`, `CastSteel`, `StarSteel`, `LayeredBillet`, `VerdantEssence`, `SalamanderIchor`, `WraithEssence`, `VoidSlimeCore`, `Ironwood`, `AshWood`, `Ebony`, `Willow` | One ID space with items. Replaces the build's `Iron`, `Verdant`, `Ember`, `Void`, `Wraith` and the metals that are cut. What a weapon calls it is a text of its own, `stock.IronIngot` = "Iron", `stock.LayeredBillet` = "Layered" |
| Modifier | `Heavy`, `Pierce`, `Layered` | The enum `ModifierId`, saved by name |
| Research | The ID of what it unlocks: `SpiritStand`, `Forked`; for a new work the material it makes: `MaelstromDraught`, `StarSteel` | Stations, modifiers and materials share no name |
| Store, link | `RawShelf`, `Rack`, `LiddedPot`, `Bin`, `Tank`; `Channel`, `Hopper`, `Pipe` |  |

Two more items exist only in code: `Ember` (state Flame, taken from a fire) and `HarvestRig`.

**Saves of the old IDs are not migrated.** `SaveFile.CurrentSchema` becomes 2 and the campaign is written to a new file, `workshop_v2.json`. A `workshop.json` of the old schema is neither read nor changed, and a new campaign starts beside it. No build with the old IDs was ever released.

## Forms

Named materials that are a substance with conditions ([_Core_Module › Items and Materials](../Core/_Core_Module.md#items-and-materials)). All others in [_Item_List](../../GDD/03_Entities/Items/_Item_List.md#made-materials) are substances.

| Form | Substance | Conditions | State |
| --- | --- | --- | --- |
| `GlowingIngot` | `IronIngot` | Hot | Solid |
| `BoundTool` | `ForgedHead` | Bound | Solid |
| `Moonwater` | `Essence` | Pure | Liquid |
| `BlightedSteel` | `CastSteel` | Tainted | Solid |
| `HexedSteel` | `CastSteel` | Tainted, Cursed | Solid |
| `BlessedSteel` | `CastSteel` | Blessed | Solid |
| `RimedSteel` | `CastSteel` | Cold | Solid |
| `ChargedShard` | `Shard` | Charged | Solid, a holder |
| `AttunedShard` | `Shard` | Attuned | Solid |
| `FrozenShard` | `Shard` | Cold | Solid |
| `WardedShard` | `Shard` | Cold, Sealed | Solid |
| `SpentShard` | `Shard` | Spent | Solid |
| `LivingGraft` | `Leather` | Living | Solid |
| `AgedVitriol` | `Sap` | Aged | Liquid |

- **Substances with a condition from birth:** `BlastingPowder` (Volatile), `Taint` (Tainted).
- **Holders:** `VerdantEssence`, `SalamanderIchor`, `WraithEssence`, `VoidSlimeCore`, `ChargedShard`.
- `QuenchedSteel` is a substance: what the bath does to it never fades and is no condition.
- `HexedSteel` keeps the taint it was cursed with, so it spoils a Pure neighbour, like `BlightedSteel`.

## The Table

Records and one row of every special case. The remaining rows follow from the GDD tables without a decision: units and conditions from [_Item_List › Made Materials](../../GDD/03_Entities/Items/_Item_List.md#made-materials), work, duration, helpers and fire from [Processing › Stations](../../GDD/06_Balancing/Processing.md#stations), kind, tier and description from [_Prop_List](../../GDD/03_Entities/Props/_Prop_List.md#stations-of-the-technology-tree), operations from [M_Operations](../../GDD/02_Systems/Processing/M_Operations.md), researches and modifiers from [M_Research](../../GDD/02_Systems/Progression/M_Research.md) and [M_Weapon_Modifiers](../../GDD/02_Systems/Crafting/M_Weapon_Modifiers.md).

```csharp
namespace Armotheca.Editor
{
    /// <summary>The technology tree of the GDD in one place. Rows only; GreyboxTree expands them.</summary>
    internal static class TechTree
    {
        public record ItemRow(string Id, string Name, int Tier, MatterState State, string Color, ItemShape Shape,
                              bool Raw = false, string FormOf = null, MaterialConditions Conditions = default, bool Holder = false);

        /// <summary>How a recipe is worked, where it differs from its station.</summary>
        public enum Work { OfStation, Strikes, Cuts, Gauge }

        /// <summary>WorkVerb: null runs alone. A station's own work is overridden by a recipe that names one.</summary>
        public record StationRow(string Id, string Name, StationKind Kind, int Tier, string Info, string[] Operations, Vector2Int Cells,
                                 float Seconds, string WorkVerb = null, int Helpers = 1, StationFire Fire = StationFire.None);

        /// <summary>
        /// In: one entry per unit; "A|B" is a choice of stock, "+Hot" a condition on top, "*Liquid", "*Fading", "*Tainted" and "*Weapon"
        /// take a whole class, "*Frozen" a frozen liquid. Out: an item ID, "Part:Blade", "+Hot" for a stand that lays a condition on the first unit, or "-Tainted" for a station that takes one away.
        /// Id: the asset is Recipe_<Id> and saves name it, so it is given by hand and never derived.
        /// Needs: a research beyond the station's own. A new work names its own research here, which is the ID of the material it makes.
        /// </summary>
        public record RecipeRow(string Id, string Station, string Out, string[] In, string Leaves = null, int StockFrom = -1,
                                Work Work = Work.OfStation, float Seconds = 0f, string Needs = null);

        public record ModifierRow(ModifierId Id, ModifierGroup Group, int Tier, bool Star, string[] Materials, ElementType? Element = null);

        /// <summary>
        /// What a modifier does in a fight, one row per modifier in the order of ModifierId. Mirrors Combat > Weapon Modifiers.
        /// Sword and Orb: "Damage*1.6", "Interval*1.25", "CritChance+0.4". Orb null: the same as Sword.
        /// </summary>
        public record AttackRow(ModifierId Id, string[] Sword, string[] Orb = null, AttackForm Form = AttackForm.None,
                                FormValues SwordForm = default, FormValues OrbForm = default, StatusValues Status = default, ActionValues Action = default);

        private static readonly Vector2Int Usual = new(2, 1), Large = new(3, 2), Round = new(2, 2);

        public static readonly StationRow[] Stations =
        {
            new("CinderKiln", "Cinder Kiln", StationKind.Maker, 1, "Burns Bog Oak down to charcoal", new[] { "Char" }, Usual, 10f, Fire: StationFire.Own),
            new("EmberheartForge", "Emberheart Forge", StationKind.Maker, 1, "A living coal smelts ore", new[] { "Smelt" }, Large, 4f, "verb.pump", 2, StationFire.Own),
            new("EmberStand", "Ember Stand", StationKind.Stand, 1, "Makes what lies on it Hot", Array.Empty<string>(), Usual, 4f, Fire: StationFire.Charcoal),
            // ... 28 more, in the order of _Prop_List
        };

        public static readonly RecipeRow[] Recipes =
        {
            new("CinderKiln_Charcoal", "CinderKiln", "Charcoal", new[] { "BogOak" }, Leaves: "Smoke"),
            new("EmberheartForge_IronIngot", "EmberheartForge", "IronIngot", new[] { "IronOre", "Charcoal" }, Leaves: "Smoke"),
            new("EmberStand_Heat", "EmberStand", "+Hot", new[] { "IronIngot|CastSteel|StarSteel|LayeredBillet" }),
            new("RuneAnvil_Blade", "RuneAnvil", "Part:Blade", new[] { "IronIngot+Hot|CastSteel+Hot|StarSteel+Hot|LayeredBillet+Hot" }, StockFrom: 0, Work: Work.Strikes),
            new("RuneAnvil_ForgedHead", "RuneAnvil", "ForgedHead", new[] { "GlowingIngot" }),
            new("CarvingSpindle_TurnedShaft", "CarvingSpindle", "TurnedShaft", new[] { "Ironwood|AshWood|Ebony|Willow" }, StockFrom: 0),
            new("CarvingSpindle_Hilt", "CarvingSpindle", "Part:Hilt", new[] { "TurnedShaft" }, StockFrom: 0, Work: Work.Cuts),
            new("RivetStamp_Rivets", "RivetStamp", "Rivets", new[] { "Wire" }),             // first, so a new stamp is set to it
            new("RivetStamp_HarvestRig", "RivetStamp", "HarvestRig", new[] { "BoundTool", "TurnedShaft", "Rivets" }, Needs: "SpiritStand"),
            new("SpiritStand_Core", "SpiritStand", "Part:Core", new[] { "Wire", "VerdantEssence|SalamanderIchor|WraithEssence|VoidSlimeCore" }, StockFrom: 1, Work: Work.Gauge),
            new("SpiritStand_BoundTool", "SpiritStand", "BoundTool", new[] { "ForgedHead" }),
            new("MinglingCrucible_MoltenSteel", "MinglingCrucible", "MoltenSteel", new[] { "IronIngot", "IronIngot", "Charcoal" }, Leaves: "Slag"),
            new("WhirlingCauldron_HideGlue", "WhirlingCauldron", "HideGlue", new[] { "ThornedPelt", "Bark" }),
            new("WhirlingCauldron_MaelstromDraught", "WhirlingCauldron", "MaelstromDraught", new[] { "Essence", "SalamanderIchor" },
                Seconds: 6f, Needs: "MaelstromDraught"),                                                       // a new work: its own research and its own time
            new("SkyStand_Moonwater", "SkyStand", "Moonwater", new[] { "Essence" }, Leaves: "Taint"),
            new("SkyStand_Clean", "SkyStand", "-Tainted", new[] { "*Tainted" }, Leaves: "Taint"),          // cleans whatever else is tainted
            new("SkyStand_ChargedShard", "SkyStand", "ChargedShard", new[] { "Shard" }, Seconds: 6f, Needs: "ChargedShard"),
            new("ShadowStand_BlightedSteel", "ShadowStand", "BlightedSteel", new[] { "CastSteel", "Taint" }),
            new("ShadowStand_HexedSteel", "ShadowStand", "HexedSteel", new[] { "BlightedSteel" }),
            new("QuenchingFont_QuenchedSteel", "QuenchingFont", "QuenchedSteel", new[] { "CastSteel+Hot", "Moonwater" }),
            new("WispSnare_SmokeWisp", "WispSnare", "SmokeWisp", new[] { "Smoke" }),                           // smoke comes from a neighbour, never from hands
            new("FrostStand_FreezeSolid", "FrostStand", "+Cold", new[] { "CastSteel|Shard" }),
            new("FrostStand_FreezeLiquid", "FrostStand", "+Cold", new[] { "*Liquid" }),
            new("ThawFont_Meltwater", "ThawFont", "Meltwater", new[] { "GlacialIceOre" }),
            new("ThawFont_Thaw", "ThawFont", "-Cold-Sealed", new[] { "*Frozen" }),
            new("WardStand_Seal", "WardStand", "+Sealed", new[] { "*Fading" }),
            new("MirrorCircle_TwinShards", "MirrorCircle", "TwinShards", new[] { "WardedShard", "WardedShard" }),
            new("SlimeVat_Scrap", "SlimeVat", "Scrap", new[] { "*Weapon", "VoidSlimeCore" }),
            new("HourglassStand_LivingGraft", "HourglassStand", "LivingGraft", new[] { "Leather", "Sap" }, Seconds: 15f),
            // ... the others, one per row of _Item_List > Made Materials
        };

        private static readonly string[] Same = Array.Empty<string>();

        public static readonly AttackRow[] Attacks =
        {
            new(ModifierId.Heavy, new[] { "Damage*1.6", "Interval*1.25" }),
            new(ModifierId.Pierce, Same, Action: new ActionValues { Kind = ActionKind.Pierce, Strength = 0.7f, Reach = 3f, Width = 1.2f, Count = 3 }),
            new(ModifierId.Forked, Same, Form: AttackForm.Forked, SwordForm: new FormValues { ShareEach = 0.65f, SpreadDegrees = 80f },
                OrbForm: new FormValues { ShareEach = 0.65f, SpreadDegrees = 24f }),
            new(ModifierId.Burn, Same, Status: new StatusValues { Kind = StatusKind.Burn, Strength = 0.2f, Seconds = 3f }),
            // ... twenty more
        };
    }
}
```

- **Compiler:** Unity's C# 9 knows records but not the type they need. Add `namespace System.Runtime.CompilerServices { internal static class IsExternalInit { } }` as `IsExternalInit.cs` in the Editor assembly.
- **Footprints:** two cells wide and one deep. `EmberheartForge` and `MinglingCrucible` take three by two, the two Circles two by two, the Assembly Bench three by two, stores two by one.
- **Order matters:** a station's recipes are offered in the order of the rows, the modifiers after them in the order of `ModifierId`. The first recipe is what a new station is set to, so a station's own works stand before the works it learns later.
- **A recipe's own time:** `Seconds` on a recipe overrides the station's, for a station whose works differ ([Processing › Stations](../../GDD/06_Balancing/Processing.md#stations)).

## What Is Generated

| From | Asset or object | Folder |
| --- | --- | --- |
| Items | `Item_<Id>`, `Catalog_Items`, `Settings_Materials` | `Data/Items`, `Data/Settings` |
| Items used as stock | `Stock_<Id>`, in `Catalog_Crafting` | `Data/Crafting` |
| Modifiers, and what they do in a fight | `Modifier_<Id>` (Crafting) from `ModifierRow`; `AttackModifier_<Id>` (Combat) from `AttackRow`, which comes with step C2 of the [build plan](../../Development_Phases/Build_Plan_Factory_And_Combat.md#c2-modifier-pipeline) together with its definition class | `Data/Crafting`, `Data/Combat` |
| Recipes | `Recipe_<Id>` | `Data/Processing` |
| Modifiers × nothing | `Recipe_Fit_<Modifier>`: one each, listed by all three component stations | `Data/Processing` |
| Stations | `Station_<Id>`, `StationCatalog`; prefab `PF_Station_<Id>` ([Station Visuals](_Processing_Module.md#station-visuals)) | `Data/Processing`, `Prefabs/Stations` |
| Stations, new works and modifiers | `Research_<Id>`, `Catalog_Research` | `Data/Progression` |
| Names and infos | The entries of `GameTexts` for items, stocks, stations, modifiers, researches | `Data/Settings/Texts_TechTree` (a text asset that `GameTexts` reads beside its own dictionary) |
| All of it | The lab scenes ([Test_Labs](../Automation/Test_Labs.md)) | `Scenes/Labs` |

The cut stations, their recipes, `Data/Processing/Step_*` of those stations, `CraftMaterial_*` and the `HotIngot_*` and `Fluid_*` items are deleted in the change that brings the table.

## Testing Notes

EditMode, over the shipped assets. These are the assertions of `tech_tree.py` and a few more:

- 31 stations, 8 new works, 24 modifiers, 63 researches, of which the five of Tier I's stations are known at the start; three modifiers per tier from three groups, one of them starred; six per group.
- Every recipe has one to three units and at most one leftover; a Mixer takes at least two units, a Circle at least two for its one, a Stand lays at least one condition or is one of the listed exceptions (the Spirit Stand; the Living Graft of the Hourglass Stand).
- A new work's station is of an earlier tier than the work; the work's research is of the tier of the material it makes, and its recipe names that research in `Needs`.
- Nothing comes from a later tier; every modifier takes a material of its own tier; every material goes into something, except the Bound Tool's and the rig's own use.
- Every raw can be found: a node or a mob drop provides it, or it is the Rejected Weapon.
- Every ID in a recipe resolves to a definition, and every form's substance exists.
- Every component station lists the same 24 fitting recipes.
