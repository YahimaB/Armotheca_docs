---
id: _Processing_Module
type: module
module: Processing
namespace: Armotheca.Processing
status: Draft
---

# Processing Module

> **Design:** [_Processing_System](../../GDD/02_Systems/Processing/_Processing_System.md) · **Map:** [_Module_Map](../_Module_Map.md) · **Overview:** [Technical Overview](../Technical_Overview.md)

**Contents:** [Scope](#scope) · [Technical Specifications](#technical-specifications) · [Architecture & Implementation Approaches](#architecture--implementation-approaches) · [Data](#data) · [Networking](#networking) · [Events](#events) · [Material Rules](#material-rules) · [Stations](#stations) · [Work Steps](#work-steps) · [Fires](#fires) · [Station Catalog](#station-catalog) · [Station Visuals](#station-visuals) · [Unity C# Reference Code](#unity-c-reference-code) · [Testing Notes](#testing-notes)

What one station does with what lies on it. How units get to it and where it stands is [_Automation_Module](../Automation/_Automation_Module.md).

## Scope

| GDD doc | Implemented in |
| --- | --- |
| [M_Resource_Processing](../../GDD/02_Systems/Processing/M_Resource_Processing.md) | [Stations](#stations): `Workstation`, `StationDefinition`, `ProcessingRecipe`, `RecipeRules`; [Fires](#fires) |
| [M_Item](../../GDD/02_Systems/Inventory/M_Item.md), [M_Item_Conditions](../../GDD/02_Systems/Inventory/M_Item_Conditions.md) | [Material Rules](#material-rules), over the types of [_Core_Module](../Core/_Core_Module.md#items-and-materials) |
| [M_Processing_Mini_Game](../../GDD/02_Systems/Processing/M_Processing_Mini_Game.md) | [Work Steps](#work-steps) |
| [M_Material_Transport](../../GDD/02_Systems/Processing/M_Material_Transport.md) | [_Automation_Module](../Automation/_Automation_Module.md) |
| [M_Station_Building](../../GDD/02_Systems/Processing/M_Station_Building.md) | [Station Catalog](#station-catalog) here; placing in [_Automation_Module › Building](../Automation/_Automation_Module.md#building) |
| [Operation_Pool](../../GDD/00_Overview/Operation_Pool.md) | [Data](#data): names on `StationDefinition`, without behaviour |
| Stations of the technology tree ([_Prop_List](../../GDD/03_Entities/Props/_Prop_List.md#stations-of-the-technology-tree)) | [Tech_Tree_Data](Tech_Tree_Data.md), [Station Visuals](#station-visuals) |
| The cut stations ([E_Smelting_Forge](../../GDD/03_Entities/Props/Workstations/E_Smelting_Forge/E_Smelting_Forge.md), [E_Anvil](../../GDD/03_Entities/Props/Workstations/E_Anvil/E_Anvil.md), [E_Quenching_Basin](../../GDD/03_Entities/Props/Workstations/E_Quenching_Basin/E_Quenching_Basin.md), [E_Woodworking_Lathe](../../GDD/03_Entities/Props/Workstations/E_Woodworking_Lathe/E_Woodworking_Lathe.md), [E_Carving_Bench](../../GDD/03_Entities/Props/Workstations/E_Carving_Bench/E_Carving_Bench.md), [E_Arcane_Extractor](../../GDD/03_Entities/Props/Workstations/E_Arcane_Extractor/E_Arcane_Extractor.md), [E_Purity_Distiller](../../GDD/03_Entities/Props/Workstations/E_Purity_Distiller/E_Purity_Distiller.md)) | Removed with the data of the technology tree; their models stay in `Art/` until the new ones have replaced them |

- [Tech_Tree_Data](Tech_Tree_Data.md): the one table all stations, materials, recipes, modifiers and researches are generated from.

---

## Technical Specifications

- **Stations:** all are the one `Workstation` component with their own `StationDefinition` asset and prefab. No station has a class.
- **Units:** at most three on a station's input tray, one on its output socket, four on its leftover tray.
- **Clocks:** station logic runs on the host tick, and only while something works or a hearth is about to go out. Mini-game cursors run on the client, which sends the timing with the strike request.
- **Performance:** 60 stations working at once in one session cost less than 0.2 ms per tick on the host; an idle station costs nothing.

---

## Architecture & Implementation Approaches

### Selected: Approach D — One workstation over recipes with up to three units and five kinds of product

**Key statements**
- **Kept from the build:** the shell with composed steps. `StationWork` runs the steps of a job, knows who works and what the mini-game shows; `AbstractWorkplace` offers the work; the ritual shares both ([_Endgame_Module](../Endgame/_Endgame_Module.md#architecture--implementation-approaches)).
- **Replaced:** `ProcessingRecipe` (one input, one output) and the inside of `Workstation`. An `ItemTray` of three units takes the place of the input socket.
- **New:** `Hearth`, `ToolSlot` and `LeftoverTray` beside the `Workstation`, each only on the prefabs that need it; `RecipeBook`, the service that knows which recipes are researched.
- A station is **set** to one recipe of its definition, an index that replicates. Everything a peer has to know (what is accepted, which steps run, what the prompt says) follows from the definition, that index and the trays.
- `RecipeRules` is pure: may this unit join the ones that lie there, are they complete, what comes out.
- **Behaviour follows the product, not the kind.** A job ends in one of five ways: a material, a component, a condition laid, a taint removed, a modifier worked in. The four kinds of the design (Maker, Mixer, Stand, Circle) decide what a station's recipes may look like, its base shape and its default work. They are a field of the definition, checked by a content test.
- **Fitting a modifier is a recipe like any other:** its first unit is the workpiece, a component of the station's kinds or a weapon that has one, the others are the modifier's materials. The three component stations list all 24.

**Key decisions**
- 31 stations differ in data; the few that differ in behaviour do so by an extra component, not by a subclass.
- The Spirit Stand is a Stand that makes tools and Cores and fits modifiers. A behaviour class per kind would need an exception for the busiest station of the tree.
- Imps, links, Bound Tools and players all have to agree on what a station takes next. That needs a setting made ahead, not a guess from the first unit that arrives.
- The quality calculation stays a pure rule fed by balancing data.

### Rejected

- **Approach A — A state machine class per station:** dozens of classes that repeat loading, output, locking and replication.
- **Approach B — One behaviour class per kind:** see the Spirit Stand above; Maker, Mixer and Circle would be the same class three times.
- **Approach C — The build's shell with one input socket and `ItemToItem`, `ItemToPart`, `PartToPart` recipes:** cannot hold two units, a choice of stock, a condition or a leftover.

---

## Data

| Definition (SO) | Field | Supplied by |
| --- | --- | --- |
| `StationDefinition` | kind, tier, operations | [_Prop_List › Stations of the Technology Tree](../../GDD/03_Entities/Props/_Prop_List.md#stations-of-the-technology-tree), [Operation_Pool](../../GDD/00_Overview/Operation_Pool.md) |
| `StationDefinition` | fire, default work step | [Processing › Stations](../../GDD/06_Balancing/Processing.md#stations) |
| `StationDefinition` | cells | [Tech_Tree_Data › The Table](Tech_Tree_Data.md#the-table) |
| `ProcessingRecipe` | units, conditions, product, leftover | [_Item_List › Made Materials](../../GDD/03_Entities/Items/_Item_List.md#made-materials), [Components](../../GDD/03_Entities/Items/_Item_List.md#components) |
| `ProcessingRecipe` (fitting) | modifier; its materials come from `ModifierDefinition` | [M_Weapon_Modifiers](../../GDD/02_Systems/Crafting/M_Weapon_Modifiers.md) |
| `UnattendedStepSettings`, `HoldToWorkSettings` | duration, helpers | [Processing › Stations](../../GDD/06_Balancing/Processing.md#stations) |
| `TimingStrikeSettings` (Blade) | strikes, zones, cursor, quality steps, starting quality | [Processing › Anvil Strike](../../GDD/06_Balancing/Processing.md#anvil-strike) |
| `HoldToWorkSettings` + `TimingStrikeSettings` (Hilt, shafts) | polishing, cuts, starting quality | [Processing › Carving](../../GDD/06_Balancing/Processing.md#carving) |
| `TemperatureHoldSettings` (Core) | hold, zone, tightening, loosening, quality | [Processing › Holding the Spirit](../../GDD/06_Balancing/Processing.md#holding-the-spirit) |
| `ProcessingSettings` | seconds to fit a modifier, share for softening a lump, pace of a Bound Tool and what it needs for timed work, size of the leftover tray, jobs per Charcoal, pieces a hearth holds, seconds a hearth glows on | [Processing › Stations](../../GDD/06_Balancing/Processing.md#stations), [Transport](../../GDD/06_Balancing/Processing.md#transport) |
| `StationCatalog` | materials to build a station, by tier | [Processing › Station Building](../../GDD/06_Balancing/Processing.md#station-building) |

`StartingQuality` moves from the station to the step settings that judge it, because a Rune Anvil makes Blades with a quality and Forged Heads without.

---

## Networking

- **Host decides everything.** Clients press or hold options ([_Interaction_Module › Networking](../Interaction/_Interaction_Module.md#networking)); choosing a recipe is `RequestSetRecipe(byte)`, refused while the station is `Loaded` or `Working`, for a recipe that is not researched, and for one that does not take every unit on the tray.
- **Replicated per station**, on change only:

  | Component | State |
  | --- | --- |
  | `Workstation` | `SyncVar<byte>` recipe, `SyncVar<StationState>`, `SyncVar<StationStall>` |
  | `ItemTray` (input), `ItemSocket` (output), `LeftoverTray` | the units |
  | `StationWork` | step index, helper count, worker, progress of work by hand (at most 10 Hz), gauge; for a step that runs alone its first and last tick, from which every peer counts |
  | `Hearth` | jobs left, whether it is alight |
  | `ToolSlot` | its socket: whether a tool sits there |

- **Late joiners** get all of it with the object's spawn; nothing is announced by RPC except the strike feedback.
- **Two players place the last unit at once:** the first request fills the tray, the second is refused with `Occupied` and keeps its unit.
- **A player leaves in the middle of the work:** `StationWork` releases the lease through `PlayerBindings`; the units stay.
- Accessibility "skip mini-games" is a per-player setting sent with the interaction request; it gives `CraftingSettings.Baseline`.

---

## Events

| Event | Raised when | Consumed by |
| --- | --- | --- |
| `Workstation.OnStateChanged` | State or stall changes | Station effects, prompt, `ToolSlot` |
| `Workstation.OnRecipeChanged` | It is set to something else | Marker, output screen, imps and links that wait |
| `Workstation.OnFinished` (host) | A job is done: product and leftover | `SmokeDrift` ([_Automation_Module › Neighbours](../Automation/_Automation_Module.md#neighbours)), feedback |
| `StationWork.OnStrikeFeedback` | A timed press is judged | Mini-game feedback, audio |
| `Hearth.OnChanged` | Fed, lit, glowing, dark | Fire view, neighbour rules |
| `RecipeBook.OnChanged` | A research has added recipes | Output screen, building menu |

---

## Material Rules

The types and the pure rules are in [_Core_Module › Items and Materials](../Core/_Core_Module.md#items-and-materials). What Processing adds:

- **A product lies on its station without a clock.** `Workstation` starts the clock in the moment a player, an imp or a link takes it (`MaterialRules.Start`).
- **While units wait on the tray** `MaterialClock` watches them like any other holder. After each change the station checks what lies there: a unit the set recipe does not take any more is put down beside the station as a `WorldItem`, so it never blocks a line.
- **When a job begins** (a station that runs alone goes to `Working`, or the first press, hold or tool tick of the first step), all clocks on the tray are cleared (`ItemTray.StopClocks`). From then on nothing on it fades, sets or bursts, and the neighbour rules skip the tray of a station that works. So `Make` always finds the units `IsComplete` found.
- **Units with a running clock come last:** from an imp or a link a station takes one only if it completes the recipe and nothing stalls. Hands may place it at any time.
- **Exact conditions:** a recipe takes a unit only with the conditions it names, ignoring Sealed (`MaterialRules.Matches`). Blessed Steel is therefore never mistaken for Cast Steel.
- **A lump** is taken by the station that has a recipe with that substance as its product, whatever it is set to, while its tray is empty. The job is that recipe's step at half its duration, and gives the unit back soft.

---

## Stations

### State

| State | Means | A player with free hands | A player with a unit |
| --- | --- | --- | --- |
| `Empty` | Nothing on the tray | Press: choose the product, if there is more than one. Hold: take the Bound Tool off, or an ember from a burning fire | Press: place |
| `Filling` | Units are missing | Press: take the last unit back. Hold: choose the product, among those that take what lies there | Press: place, if it is missing |
| `Loaded` | Complete, waits for hands | The work option, press or hold as its step says; the other trigger takes the last unit back | — |
| `Working` | Somebody, a tool or the station itself works | The work option | — |

- **A finished product** is not a state. It lies on the output socket, and *Take* comes before every other press option while it is there. The tray can be filled for the next job meanwhile; that job starts when the socket is free. While a job runs the tray takes nothing.
- **`StationStall`** says why a complete station does not start: `None`, `OutputFull`, `TrayFull` (leftovers), `NoFire`. The prompt and the marker show it.
- **Alone:** if the first step runs unattended and nothing stalls, the station goes from `Filling` to `Working` by itself.

### What a station accepts

`Workstation` implements `IItemStop`. `Accepts(item)` answers for the set recipe, whatever lies there now; `TryReceive(item)` also needs a free place for that unit. In this order:

1. A unit the set recipe takes.
2. Charcoal, or an ember, if it has a hearth that can use it.
3. **Hands only:** a Bound Tool, if the station has a `ToolSlot` that is empty. This comes before the next point, or a tool at the Rivet Stamp would always start a rig.
4. **Hands only:** a unit that a researched recipe of this station takes together with what lies there. The station is set to the first such recipe, then takes the unit; a player who wants another one of those that fit changes it afterwards. So a Blade and then a Forged Head on the Rune Anvil are Pierce without a menu.
5. **Hands only:** a lump of one of its products, while the tray is empty.

### Which recipes are offered

`RecipeBook` (plain service in `SessionScope`) answers `IsAvailable(recipe)`: the station is researched, the recipe's `NeededResearch` is done, and for a fitting recipe its modifier is. It listens to `ResearchManager.OnResearched` ([_Progression_Module](../Progression/_Progression_Module.md#research)). An unavailable recipe is not listed and never matched.

### Finishing a job

1. `RecipeRules.Make` builds the product from the units, the recipe and the collected quality.
2. The tray is cleared, the product goes onto the output socket, the leftover onto its tray.
3. A leftover in the state Vapour is not put anywhere: `OnFinished` reports it, and a Wisp Snare beside the station may take it.
4. The hearth, if any, burns one job.

---

## Work Steps

A recipe names its steps; without any it uses the station's default step. `StationWork.Configure` is called whenever the recipe changes, on every peer.

| Step settings | Trigger | Used for |
| --- | --- | --- |
| `UnattendedStepSettings` (new) | None: runs alone for its duration | The stations marked "Alone" in the balancing sheet |
| `HoldToWorkSettings` | Hold | Every other plain job; fitting a modifier |
| `TimingStrikeSettings` | Press | A Blade; the cuts of a Hilt or a shaft, after a `HoldToWorkSettings` for polishing |
| `TemperatureHoldSettings` | Hold, with a gauge | A Core |

- **A Bound Tool** is `ToolSlot`: a socket for the tool, a host-side worker, and the rule that it only works while nobody attends (`StationWork.IsAttended`). It advances a hold step by its pace; timed steps and gauges take it the seconds of `ProcessingSettings`, count as skipped and give the baseline. It is put on like any unit and taken off with a short hold while the station is empty.
- A station has a `ToolSlot` if any of its recipes wants hands: the Spirit Stand does for a Core and for modifiers, although it binds a tool alone.
- **`StartingQuality`** is a field of the timed step settings; the highest of a job's steps counts, and work without a quality has none.
- **Quality** is collected only by recipes whose product is a component. Fitting keeps the workpiece's quality.

---

## Fires

- `Hearth` sits on the prefab of every station whose definition says `Charcoal`. It holds jobs, not pieces: a piece of Charcoal adds the jobs of `ProcessingSettings`, up to two pieces.
- **Three conditions**, from two replicated values: *Lit* (jobs > 0), *Glowing* (no jobs, tick < glow end), *Dark*. Charcoal lights a glowing hearth; a dark one takes Charcoal but stays dark until an `Ember` is brought. An ember is taken only by a hearth that is dark or glowing.
- The last job of a hearth starts the glow. A deadline tick is compared by the hearth itself, which ticks only while it glows.
- A new station is spawned with one piece in a lit hearth.
- Stations whose fire is their `Own` count as lit fires for embers and for the neighbour rules while they work; the Emberheart Forge always does (`StationDefinition.NeverGoesOut`).

---

## Station Catalog

- `StationCatalog` (`Data/Processing/StationCatalog.asset`) lists a `CatalogEntry` per station and store: definition, prefab (a `GridPiece`), the station whose research brings it and `MaterialAmount`s. Both types belong to [_Automation_Module](../Automation/_Automation_Module.md#building), because a prefab on a floor is a piece.
- A second list holds stores and links: `StoreCatalogEntry` with a `StoreDefinition` or a `LinkDefinition`, both declared in [_Interaction_Module › Stores](../Interaction/_Interaction_Module.md#stores), its prefab, and the ID of the first station that makes its state, which is what makes it available.
- `ProcessingSessionInstaller` registers catalog and `RecipeBook` in `SessionScope`; the building menu reads both.
- What a station accepts is not stored: `StationDefinition.AcceptedInputs()` derives it from its recipes, one sample unit each.

---

## Station Visuals

Another session makes the models while the code is written, so a prefab must work without its model and pick it up later by a rebuild alone. `GreyboxStations` builds `Prefabs/Stations/PF_Station_<Id>`:

1. **With a model:** if `Assets/_Project/Art/Shop/Workstations/<Id>/SM_Shop_<Id>.fbx` exists, it is placed under a child `Body`. The empties `Socket_Input`, `Socket_Output` and `Interact_Point` are found by name anywhere below it. Solid collision comes from its `COL_` meshes, each of which becomes a box of its size and is not drawn, or from one box around its bounds.
2. **Without:** a white block in the base shape of its kind, tinted by tier:

   | Kind | Shape |
   | --- | --- |
   | Maker | A block over its whole footprint, 0.9 m high, with a smaller block at the back |
   | Mixer | A round-bellied vessel: a squashed sphere on a low cylinder |
   | Stand | A square plinth of 0.8 m with the first letter of its condition floating above it, in the condition's colour |
   | Circle | A flat ring on the floor, without a solid collider: players walk over it |

3. **Always, by the builder:** trigger volume over the footprint, `Workstation`, `StationWork`, `ItemTray` at `Socket_Input` (its units lie side by side), `ItemSocket` at `Socket_Output`, `GridPiece` with the footprint, `RouteStop` on the standing cell, marker, effects, feedback. `ToolSlot`, `Hearth` and `LeftoverTray` where the definition asks for them; their anchors are `Socket_Tool`, `Socket_Hearth` and `Socket_Leftover` if the model has them, else fixed points at the back, the front and the right side.
4. **Missing sockets** fall back to those of the white block, with a warning that names the model. A model that is larger than its footprint by more than 0.3 m is reported the same way. Neither stops the build.
5. The front of model and prefab is +Z, the pivot the middle of the footprint on the floor.
6. **One model, several works.** A stand that lays several conditions is one model with a part for each: `Part_Sign_Moon`, `Part_Sign_Storm`, `Part_Sign_Dawn` on the Sky Stand, and `Part_Slit_<Sign>` where the slit changes too. A recipe row names its sign, and `StationSigns` shows the parts of the work the station is set to. A model without such parts keeps all it has. A `Part_` object moves while the station works; a `Part_Slit_` stays still.
7. A prefab whose station has no row any more is deleted by the builder, like its definition.

---

## Unity C# Reference Code

**Status**
- **In the build** the class is split: `StationHands` holds the options and what a player's press or hold does, `StationStop` is the `IItemStop`, `StationIntake` answers what fits, `StationJobs` starts and ends jobs on the host (a `StationJob` is the recipe, or softening a lump), and `StationGrip` is the short hold for a second thing at the same button (take back, take an ember). `StationChoice`, a session service, carries the wish to choose a product to the interface.
- `StationWork`, `AbstractWorkplace`, `HoldToWorkStep`, `TimingStrikeStep` and `TemperatureHoldStep` are not repeated here: the build's versions stay, apart from what [Work Steps](#work-steps) says.

### Definitions

```csharp
using System;
using System.Collections.Generic;
using UnityEngine;
using Armotheca.Core;
using Armotheca.Crafting;

namespace Armotheca.Processing
{
    public enum StationKind : byte { Maker, Mixer, Stand, Circle }
    public enum StationFire : byte { None, Own, Charcoal }
    public enum StationState : byte { Empty, Filling, Loaded, Working }
    public enum StationStall : byte { None, OutputFull, TrayFull, NoFire }

    /// <summary>Which units an ingredient takes. All but Listed are whole classes.</summary>
    public enum IngredientClass : byte { Listed, AnyLiquid, AnyFrozenLiquid, AnyFading, AnyTainted, AnyWeapon, Workpiece }

    /// <summary>The five ways a job ends.</summary>
    public enum ProductKind : byte { Material, Component, Condition, Cleansing, Modifier }

    [Serializable]
    public struct ListedUnit
    {
        public string SubstanceId;
        public MaterialConditions Conditions;   // exactly these, apart from Sealed
    }

    /// <summary>One unit of a recipe. Several listed units are a choice of stock.</summary>
    [Serializable]
    public class Ingredient
    {
        [field: SerializeField] public IngredientClass Class { get; private set; }
        [SerializeField] private List<ListedUnit> _choices = new();

        public IReadOnlyList<ListedUnit> Choices => _choices;

        public bool Takes(in ItemValue item, StationDefinition station, ItemCatalog items)
        {
            switch (Class)
            {
                case IngredientClass.Listed:
                    foreach (ListedUnit choice in _choices)
                        if (MaterialRules.Matches(item, choice.SubstanceId, choice.Conditions)) return true;
                    return false;
                case IngredientClass.AnyLiquid: return MaterialRules.StateOf(item, items) == MatterState.Liquid;
                case IngredientClass.AnyFrozenLiquid: return item.Has(MaterialConditions.Cold) && items.FormOf(item).State == MatterState.Liquid;
                case IngredientClass.AnyFading: return MaterialRules.CanFade(item, items) && MaterialRules.StateOf(item, items) == MatterState.Solid;
                case IngredientClass.AnyTainted: return item.Has(MaterialConditions.Tainted) && !item.Has(MaterialConditions.Cursed) && item.ItemId != "Taint";
                case IngredientClass.AnyWeapon: return item.Category == ItemCategory.Weapon;
                case IngredientClass.Workpiece: return ModifierRules.HasPart(item, station.ComponentKinds);
                default: return false;
            }
        }
    }

    [CreateAssetMenu(menuName = "Armotheca/Processing/Recipe")]
    public class ProcessingRecipe : ScriptableObject
    {
        [SerializeField] private List<Ingredient> _ingredients = new();                 // 1-3, one per unit
        [SerializeField] private List<AbstractProcessStepSettings> _steps = new();      // empty: the station's default step
        [SerializeField] private List<string> _neededResearch = new();                  // beyond the station itself

        [field: SerializeField] public ProductKind Product { get; private set; }
        [field: SerializeField] public ItemDefinition Output { get; private set; }       // Material: a substance or a form
        [field: SerializeField] public ComponentKind Component { get; private set; }     // Component
        [field: SerializeField] public MaterialConditions Conditions { get; private set; } // Condition: laid. Cleansing: removed
        [field: SerializeField] public ModifierDefinition Modifier { get; private set; } // Modifier
        [field: SerializeField] public int StockFrom { get; private set; } = -1;         // index of the ingredient that decides the stock
        [field: SerializeField] public ItemDefinition Leftover { get; private set; }

        public IReadOnlyList<Ingredient> Ingredients => _ingredients;
        public IReadOnlyList<AbstractProcessStepSettings> Steps => _steps;
        public IReadOnlyList<string> NeededResearch => _neededResearch;
    }

    [CreateAssetMenu(menuName = "Armotheca/Processing/Station")]
    public class StationDefinition : ScriptableObject
    {
        [SerializeField] private List<ProcessingRecipe> _recipes = new();         // the order in which they are offered
        [SerializeField] private List<string> _operations = new();
        [SerializeField] private List<ComponentKind> _componentKinds = new();     // what it makes and fits modifiers into; empty for most

        [field: SerializeField] public string StationId { get; private set; }
        [field: SerializeField] public StationKind Kind { get; private set; }
        [field: SerializeField] public int Tier { get; private set; }
        [field: SerializeField] public Vector2Int Cells { get; private set; }
        [field: SerializeField] public StationFire Fire { get; private set; }
        [field: SerializeField] public bool NeverGoesOut { get; private set; }
        [field: SerializeField] public AbstractProcessStepSettings DefaultStep { get; private set; }

        public IReadOnlyList<ProcessingRecipe> Recipes => _recipes;
        public IReadOnlyList<string> Operations => _operations;
        public IReadOnlyList<ComponentKind> ComponentKinds => _componentKinds;
        public string NameKey => "station." + StationId;
    }
}
```

### Recipe Rules

```csharp
using System.Collections.Generic;
using Armotheca.Core;
using Armotheca.Crafting;

namespace Armotheca.Processing
{
    /// <summary>Which units belong to a recipe and what they become. Pure. Units may lie on the tray in any order.</summary>
    public static class RecipeRules
    {
        /// <summary>True if the units on the tray and this one can all find an ingredient of their own.</summary>
        public static bool CanJoin(ProcessingRecipe recipe, IReadOnlyList<ItemValue> placed, in ItemValue item,
                                   StationDefinition station, ItemCatalog items)
        {
            if (placed.Count >= recipe.Ingredients.Count) return false;
            var units = new List<ItemValue>(placed) { item };
            return Assign(recipe, units, station, items) != null;
        }

        public static bool IsComplete(ProcessingRecipe recipe, IReadOnlyList<ItemValue> placed, StationDefinition station, ItemCatalog items) =>
            placed.Count == recipe.Ingredients.Count && Assign(recipe, placed, station, items) != null;

        public static ItemValue Make(ProcessingRecipe recipe, IReadOnlyList<ItemValue> placed, int quality,
                                     StationDefinition station, ItemCatalog items, CraftingCatalog crafting)
        {
            int[] unitOf = Assign(recipe, placed, station, items);
            ItemValue main = placed[unitOf[0]];
            string stock = recipe.StockFrom < 0 ? null : StockOf(placed[unitOf[recipe.StockFrom]]);
            switch (recipe.Product)
            {
                case ProductKind.Component: return new WeaponComponentData(stock, recipe.Component, quality).ToItem();
                case ProductKind.Condition: return MaterialRules.Lay(main, recipe.Conditions);
                case ProductKind.Cleansing: return main.With(main.Conditions & ~recipe.Conditions).WithClock(0);
                case ProductKind.Modifier: return ModifierRules.Fit(main, station.ComponentKinds, recipe.Modifier, crafting);
                default: return MaterialRules.Create(recipe.Output, stock);
            }
        }

        /// <summary>A Turned Shaft remembers its timber; a metal, an essence and a timber are their own stock.</summary>
        private static string StockOf(in ItemValue unit) => unit.StockId ?? unit.ItemId;

        /// <summary>For each ingredient the index of its unit, or null. With three units at most, trying all orders is enough.</summary>
        private static int[] Assign(ProcessingRecipe recipe, IReadOnlyList<ItemValue> units, StationDefinition station, ItemCatalog items)
        {
            var unitOf = new int[recipe.Ingredients.Count];
            for (int i = 0; i < unitOf.Length; i++) unitOf[i] = -1;
            return Place(0) ? unitOf : null;

            bool Place(int unit)
            {
                if (unit == units.Count) return true;
                for (int i = 0; i < unitOf.Length; i++)
                {
                    if (unitOf[i] >= 0 || !recipe.Ingredients[i].Takes(units[unit], station, items)) continue;
                    unitOf[i] = unit;
                    if (Place(unit + 1)) return true;
                    unitOf[i] = -1;
                }
                return false;
            }
        }
    }
}
```

- `CanJoin` runs when a unit arrives and when a prompt is built (10 Hz, one target), so its small allocations are accepted.
- A fitting recipe also needs `ModifierRules.CanFit` for its workpiece ([_Crafting_Module › Modifiers](../Crafting/_Crafting_Module.md#modifiers)): `Workstation.Takes`, the one question behind `Accepts`, `TryReceive` and the prompt, asks it for every workpiece and refuses with `NoRoom` when the component already carries two other modifiers.

### Workstation (host side, shortened)

```csharp
namespace Armotheca.Processing
{
    /// <summary>
    /// The one station component: what it is set to, what lies on it, and when a job starts and ends. The steps run in the
    /// StationWork beside it. Host-authoritative.
    /// </summary>
    public class Workstation : AbstractWorkplace, IItemStop
    {
        // [SerializeField] _definition, _inputs (ItemTray), _output (ItemSocket); optional: _leftovers, _hearth, _tool
        // [Inject] _items, _crafting, _recipes (RecipeBook), _clock
        // SyncVar<byte> _recipe; SyncVar<StationState> _state; SyncVar<StationStall> _stall

        // ---------- IItemStop: imps and links (Automation > Stops) ----------

        /// <summary>What lies there now, else what the recipe makes; components and what a stand gives back are solids until seen.</summary>
        public MatterState? GivesState => !_output.IsEmpty ? MaterialRules.StateOf(_output.Content, _items)
                                          : Recipe.Output ? Recipe.Output.State : MatterState.Solid;

        public bool Accepts(in ItemValue item) => (_hearth && _hearth.CanUse(item)) || Takes(item, NothingPlaced);

        public bool TryFindFor(IItemStop target, out ItemValue item)
        {
            item = _output.Content;
            return !item.IsNone && (target == null || target.Accepts(item));
        }

        public bool CanReceive(in ItemValue item)
        {
            if (_hearth && _hearth.CanFeed(item)) return true;
            if (State == StationState.Working || !Takes(item, _inputs.Items)) return false;
            bool isLast = _inputs.Count + 1 == Recipe.Ingredients.Count;
            return !MaterialRules.CanFade(item, _items) || (isLast && FindStall() == StationStall.None);   // else it waits where it is
        }

        public bool TryReceive(in ItemValue item)
        {
            if (!CanReceive(item)) return false;
            if (_hearth && _hearth.TryFeed(item)) return true;
            _inputs.Add(item);
            Refresh();
            return true;
        }

        public bool TryGive(in ItemValue wanted, out ItemValue item)
        {
            item = _output.Content;
            if (item.IsNone || !item.Equals(wanted)) return false;
            _output.Remove();
            item = MaterialRules.Start(item, _items, _clock);   // the clock starts when it leaves
            Refresh();
            return true;
        }

        private bool Takes(in ItemValue item, IReadOnlyList<ItemValue> placed)
        {
            if (!RecipeRules.CanJoin(Recipe, placed, item, _definition, _items)) return false;
            return Recipe.Product != ProductKind.Modifier || !ModifierRules.HasPart(item, _definition.ComponentKinds)
                   || ModifierRules.CanFit(item, _definition.ComponentKinds, Recipe.Modifier, _crafting);
        }

        /// <summary>After every change of a tray, the socket, the hearth or the recipe.</summary>
        private void Refresh()
        {
            if (State == StationState.Working) return;                           // a job that runs is not disturbed
            PutDownWhatDoesNotFit();                                              // faded or set while it waited
            if (!RecipeRules.IsComplete(Recipe, _inputs.Items, _definition, _items))
            {
                SetState(_inputs.IsEmpty ? StationState.Empty : StationState.Filling, StationStall.None);
                return;
            }

            StationStall stall = FindStall();
            if (stall != StationStall.None || !Work.StepSettings.RunsAlone)
            {
                SetState(StationState.Loaded, stall);
                return;
            }

            BeginJob();
            Work.RunAlone();
        }

        /// <summary>Also called by the first press, hold or tool tick of a job.</summary>
        private void BeginJob()
        {
            _inputs.StopClocks();
            SetState(StationState.Working, StationStall.None);
        }

        private StationStall FindStall()
        {
            if (!_output.IsEmpty) return StationStall.OutputFull;
            if (Recipe.Leftover && Recipe.Leftover.State != MatterState.Vapour && _leftovers.IsFull) return StationStall.TrayFull;
            return _hearth && !_hearth.IsLit ? StationStall.NoFire : StationStall.None;
        }

        private void Finish()   // StationWork.OnStepCompleted, last step
        {
            ItemValue product = RecipeRules.Make(Recipe, _inputs.Items, Work.Quality.Final(_crafting.Settings), _definition, _items, _crafting);
            _inputs.Clear();
            _output.TryInsert(product);
            if (Recipe.Leftover && Recipe.Leftover.State != MatterState.Vapour) _leftovers.Add(MaterialRules.Create(Recipe.Leftover));
            if (_hearth) _hearth.BurnOneJob();
            SetState(StationState.Empty, StationStall.None);
            OnFinished?.Invoke(product, Recipe.Leftover);
            Refresh();
        }
    }
}
```

---

## Testing Notes

- EditMode, `RecipeRules`: units join in any order; a third Iron Ingot is refused by the Mingling Crucible; Blessed Steel is refused where Cast Steel is asked for, sealed hot steel is taken where hot steel is; the stock of a Hilt is the timber of its shaft, that of a Core its essence.
- EditMode, whole stations without a network, as `ProcessingTests` does today: a job alone, by hold, by strikes and by a tool; a full tray, a full socket and a dark hearth stall and start again by themselves; molten metal does not set during the long job of a Casting Bed; a hot ingot that cools on the tray lies beside the station; a lump comes back soft.
- EditMode, content: [Tech_Tree_Data › Testing Notes](Tech_Tree_Data.md#testing-notes).
- Quality: all strikes perfect gives Flawless, all off-beat Crude, skipped or done by a tool the baseline. Fitting a modifier changes no quality.
- Host and client: both see the same setting, units and stall after a late join in the middle of a job.
