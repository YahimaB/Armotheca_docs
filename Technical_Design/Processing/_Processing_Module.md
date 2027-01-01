---
id: _Processing_Module
type: module
module: Processing
namespace: Armotheca.Processing
status: Draft
---

# Processing Module

> **Design:** [_Processing_System](../../GDD/02_Systems/Processing/_Processing_System.md) · **Map:** [_Module_Map](../_Module_Map.md) · **Overview:** [Technical Overview](../Technical_Overview.md)

**Contents:** [Scope](#scope) · [Class Diagram](#class-diagram) · [Technical Specifications](#technical-specifications) · [Architecture](#architecture--implementation-approaches) · [Stations](#stations) · [Works](#works) · [Jobs](#jobs) · [Strikes](#strikes) · [The Bench](#the-bench) · [Windows](#windows) · [Fires](#fires) · [Imps](#imps) · [Lines](#lines) · [Saving](#saving) · [What Can Be Made](#what-can-be-made) · [Data](#data) · [Networking](#networking) · [Events](#events) · [Adding a Station](#adding-a-station) · [Reference Code](#unity-c-reference-code) · [Testing Notes](#testing-notes) · [Waits for Later Steps](#waits-for-later-steps)

## Scope

| GDD doc | Implemented in |
| --- | --- |
| [_Processing_System](../../GDD/02_Systems/Processing/_Processing_System.md) | [Architecture](#architecture--implementation-approaches); why a station stands still: [Jobs](#jobs) |
| [M_Processing_Mini_Game](../../GDD/02_Systems/Processing/M_Processing_Mini_Game.md) | [Strikes](#strikes) |
| [M_Assembly](../../GDD/02_Systems/Crafting/M_Assembly.md), [E_Assembly_Bench](../../GDD/03_Entities/Props/Workstations/E_Assembly_Bench/E_Assembly_Bench.md) | [The Bench](#the-bench) |
| [M_Weapon_Modifiers › Working One In](../../GDD/02_Systems/Crafting/M_Weapon_Modifiers.md#working-one-in) | [Works](#works) |
| [M_Material_Processing](../../GDD/02_Systems/Processing/M_Material_Processing.md) | [Stations](#stations), [Works](#works), [Jobs](#jobs), [Fires](#fires), [Imps](#imps); what leaves the input when its clock ends: [_Inventory_Module › Clocks](../Inventory/_Inventory_Module.md#clocks) |
| [_Prop_List › Stations](../../GDD/03_Entities/Props/_Prop_List.md#stations) | [Data](#data) |
| [M_Helpers › Making and Merging](../../GDD/02_Systems/Transport/M_Helpers.md#making-and-merging) | [Works](#works) |
| [UI_Station_Marker](../../GDD/05_UI/World/UI_Station_Marker.md), [UI_Options](../../GDD/05_UI/Screens/UI_Options.md) | State here; the views in [_UI_Module › Station Marker](../UI/_UI_Module.md#station-marker) and [Options](../UI/_UI_Module.md#options) |

---

## Class Diagram

```mermaid
classDiagram
    direction LR

    class Workstation {
        <<networked component, Runtime>>
        Definition : StationDefinition
        Work : AbstractStationWork
        IsWorking : bool
        Input : SlotInventory
        Output : SlotInventory
        Fuel : SlotInventory
        HasLitFire : bool
        Stall : BlockedReason
        Progress01 : float
        GetOptions(playerId, buffer) int
        Interact(optionId, playerId) void
        TermsOf(optionId) HoldTerms
        BeginHold(optionId) void
        CompleteHold(optionId, playerId) void
        Strike(height) void
        Preview : ItemValue
        Seat : SlotInventory
        HasImp : bool
    }
    class StrikeRules {
        <<static, Domain>>
        Judge(height, settings) StrikeResult
        ChangeOf(result, settings) int
    }
    class WeaponRules {
        <<static, Crafting>>
    }
    class ModifierRules {
        <<static, Crafting>>
    }
    class StationJobs {
        <<network module, Runtime>>
        Work : AbstractStationWork
        IsWorking : bool
        Stall : BlockedReason
        StrikesDone01 : float
        GetBar() NetworkBar
        Open(definition, input, output, findTray, findHearth) void
        Accepts(unit, slot) bool
        StrikesMade : int
        LastStrike : StrikeResult
        SetWork(work) void
        BarSeconds : float
        TryBegin() bool
        CompleteBar() void
        Strike(result) void
    }
    class StationRunner {
        <<network module, Runtime>>
        IsRunning : bool
        Open(definition, findJobs, findSeat, findHold, findInventories) void
        GoOn() void
        Rest() void
    }
    class ImpSeat {
        <<network module, Runtime>>
        Slots : SlotInventory
        Pace : float
        Open() void
        Accepts(unit, slot) bool
    }
    class Hearth {
        <<network module, Runtime>>
        Fuel : SlotInventory
        IsBurning : bool
        Open() void
        Accepts(unit, slot) bool
        BurnOneJob() void
    }
    class StationOptions {
        <<static, Runtime>>
        Write(station, backpack, accepts, isBusy, ember, buffer) int
        TryFindOtherWork(station, backpack, out slot, out work) bool
        FindWork(station, optionId) AbstractStationWork
    }
    class StationDefinition {
        <<asset, Data>>
        StationId : string
        VerbKey : string
        MaxPlayers : int
        Fire : StationFire
        Works : AbstractStationWork[]
        WorksAlone : bool
        IsBench : bool
        HasWindow : bool
        HasImpSeat : bool
        InputSlotCount : int
        TryFindWorkFor(unit, input, out work) bool
        FindWorkFor(parts) AbstractStationWork
    }
    class AbstractStationWork {
        <<abstract, Data>>
        Ingredients : StationIngredient[]
        Leftover : ItemDefinition
        Seconds : float
        NameKey : string
        MakeKey : string
        MakesKey : string
        IsStruck : bool
        HasPreview : bool
        SlotKeyOf(slot) string
        IngredientKeyOf(slot) string
        Accepts(unit, slot) bool
        Accepts(unit, slot, input) bool
        IngredientAt(slot, input) StationIngredient
        AcceptsAll(input) bool
        HasUnits(input) bool
        RefusalFor(input) BlockedReason
        FindModifier(input) ModifierDefinition
        Make(input, quality) ItemValue
        PreviewOf(input) ItemValue
        HasRoom(input, output) bool
    }
    class AbstractProductWork {
        <<abstract, Data>>
        Product : ItemDefinition
    }
    class MaterialWork {
        <<Data>>
    }
    class ComponentWork {
        <<Data>>
    }
    class WeaponWork {
        <<Data>>
    }
    class ConditionWork {
        <<Data>>
        Lays : MaterialConditions
    }
    class ModifierWork {
        <<Data>>
        Modifiers : ModifierDefinition[]
        IntoPayload : bool
    }
    class HelperWork {
        <<Data>>
        Products : ItemDefinition[]
    }
    class StationIngredient {
        <<Data>>
        Items : ItemDefinition[]
        Conditions : MaterialConditions
        IsLump : bool
        Count : int
        Matches(unit) bool
    }
    class ProcessingSettings {
        <<asset, Data>>
        JobsPerCharcoal : int
        GlowSeconds : float
        StrikesPerComponent : int
        BaseQuality : int
        PerfectZone, GoodZone : Vector2
        StrikeFrom : float
        ImpPaces : float[]
        ImpRestSeconds : float
        Charcoal : ItemDefinition
        Ember : ItemDefinition
    }
    class NetworkInventory {
        <<network module, Inventory>>
    }
    class NetworkHold {
        <<network module, Interaction>>
    }
    class NetworkBar {
        <<network module, Interaction>>
        Progress01 : float
        Fill(speed, onFull) void
        Stop() void
        Clear() void
    }
    class MaterialStorage {
        <<networked component, Interaction>>
    }
    class InventoryTransfer {
        <<session service, Inventory>>
    }
    class IItemFilter {
        <<interface, Inventory>>
        Accepts(unit, slot) bool
    }

    IItemFilter <|.. StationJobs : implements, for the input
    IItemFilter <|.. Hearth : implements, for its fuel
    IItemFilter <|.. ImpSeat : implements, for its slot

    AbstractStationWork <|-- AbstractProductWork : derives
    AbstractProductWork <|-- MaterialWork : derives
    AbstractProductWork <|-- ComponentWork : derives
    AbstractProductWork <|-- WeaponWork : derives
    AbstractStationWork <|-- ConditionWork : derives
    AbstractStationWork <|-- ModifierWork : derives
    AbstractStationWork <|-- HelperWork : derives

    StationDefinition o-- AbstractStationWork : holds many
    AbstractStationWork o-- StationIngredient : holds many
    Workstation *-- StationDefinition : contains
    Workstation *-- NetworkInventory : contains the input and the output
    Workstation *-- NetworkHold : contains
    StationJobs *-- NetworkBar : contains that of the job
    NetworkHold ..> NetworkBar : fills that of the job
    Workstation *-- StationJobs : contains
    Workstation *-- Hearth : contains
    Workstation *-- StationRunner : contains
    Workstation *-- ImpSeat : contains
    Workstation *-- MaterialStorage : contains the leftover tray
    Hearth *-- NetworkInventory : contains the fuel
    ImpSeat *-- NetworkInventory : contains the slot

    Workstation ..> StationOptions : uses
    Workstation ..> StrikeRules : uses
    StationJobs ..> StrikeRules : uses
    AbstractProductWork ..> WeaponRules : uses
    WeaponWork ..> WeaponRules : uses
    ModifierWork ..> ModifierRules : uses
    Workstation ..> InventoryTransfer : uses
    StationJobs ..> InventoryTransfer : uses
    StationJobs ..> Hearth : asks for fire, burns one job
    StationRunner ..> StationJobs : begins jobs, fills its bar
    StationRunner ..> ImpSeat : asks for the pace
    StationRunner ..> NetworkHold : asks whether a player works
    Hearth ..> InventoryTransfer : uses
    Hearth ..> ProcessingSettings : uses
```

`NetworkInventory`, `InventoryTransfer` and `IItemFilter` belong to [_Inventory_Module](../Inventory/_Inventory_Module.md), `NetworkHold`, `NetworkBar` and `MaterialStorage` to [_Interaction_Module](../Interaction/_Interaction_Module.md), `WeaponRules` and `ModifierRules` to [_Crafting_Module](../Crafting/_Crafting_Module.md).

---

## Technical Specifications

- **Dependencies:** `Armotheca.Processing` references Core, Inventory, Interaction, Crafting and Progression.
- **An idle station does not tick.** A job is looked for when a slot changes, and only a station ticks at which a bar fills by itself or an imp rests. What an idle one costs, on every peer, is the comparison per frame of its marker and its flame ([Events](#events)).
- **Works per station:** the list of options holds them all, so their number is bound by `InteractionOption.MaxPerTarget`.

---

## Architecture & Implementation Approaches

### Selected: Approach E — One station over works that are data

**Key statements**
- `Workstation` is the one class for all stations. What they differ in is a `StationDefinition` with its works, and the prefab.
- A work is a recipe: its ingredients, its leftover, its time and what it gives. `AbstractStationWork` is what all works share, and each kind of work is a small class with its own data and rules. A station is set to one of them, by its place in the list.
- The kind of a station is a rule for the design of its recipes and its look. No code asks for it.
- Everything a peer has to know follows from the definition, the work, the job and the replicated slots.
- A station has three inventories, each a `NetworkInventory`, and a leftover tray that is a `MaterialStorage` on a child object.
- `Workstation` is what a player sees and does there. Four modules, declared as fields, have the rest, each with its own replicated state: `StationJobs` the work, the job and its bar, `StationRunner` what works without a player, `Hearth` the fuel and the fire, `ImpSeat` the place for an imp.
- Working by hand is the station's `NetworkHold`. A station that works alone uses the same hold to be loaded.

**Key decisions**
- Stations differ in what goes in and what comes out, so a table can say it all, and the next station costs a row and a prefab.
- A job uses its units up as it begins and remembers only what it gives. So nothing in it can set or fade, and no slots are needed for a running job.
- The tray is a storage that only gives, so what a player does there is written already.
- Softening a lump is a work whose ingredient is a lump, so it needs no rule of its own.
- What differs between the works stands in the class of the kind, and the station asks every work the same questions. So a new kind is a class and a method of the table, and no other kind changes.
- Joining two parts and working a modifier in are works too: something goes in, a player holds, one thing comes out. What they give is a rule of Crafting ([_Crafting_Module](../Crafting/_Crafting_Module.md)), and a station needs no second class for them.

### Rejected

- **Approach A — A state machine class per station:** dozens of classes that repeat loading, output and replication.
- **Approach B — One behaviour class per kind of station:** Maker, Mixer and Circle would be the same class three times, and a Stand differs only in what its recipe gives.
- **Approach C — One input socket and recipes from one item to one item** (the first build): cannot hold two units, a condition or a leftover.
- **Approach D — One workstation with a component each for its hands, its intake, its jobs, its tray and its steps** (the build on `master`): nine classes passed one state around; replicated slots and holds that are fields now do most of what they did. `StationJobs` is no way back to it: the state of the job is its own, and nothing else writes it.
- **Approach F — An `AssemblyBench` of its own** (the build on `master`): it had sockets, a strike and an output that a station has as its input, its hold and its output, and it wrote its options a second time.
- **Approach G — One work for each modifier:** 24 rows in a list that has room for 16 options, and a player would name what the material in their backpack says already.
- **Approach I — An imp as one more player at the hold:** a hold is somebody at a button, who can be out of reach, let go and leave the game, and there is one at a station at a time. A station that works alone is loaded by a hold while its job runs. What the two share is the bar, and that is a module of its own.
- **Approach J — A progress for each who works** (built first): the hold, the imp and the job each had their own count, and it was handed over each time that somebody else went on.
- **Approach H — One class for all kinds of work,** told apart by which of its fields are filled: every method asked again which kind it was, and each new kind would have touched them all.

---

## Stations

`Workstation` is a target ([_Interaction_Module › Adding a Target](../Interaction/_Interaction_Module.md#adding-a-target)) that moves units.

- **The input** has as many slots as the widest work of the station has ingredients. `StationJobs` is its filter: a slot takes what the ingredient of the same number names in the work the station is set to.
- **The output** has one slot, takes anything and holds up every clock. No option gives into it.
- **What it offers** is written by `StationOptions`, a static class beside it, from replicated state only. It has the IDs of the options that are the station's own; what moves units it leaves to `UnitOptions`.
- **The press** is `UnitOptions.WritePress` with the output to take from, and the input and the fuel to give to ([_Interaction_Module › Moving Units](../Interaction/_Interaction_Module.md#moving-units)).
- **The press that sets the work** stands in place of a press that is blocked: where the input is empty and no job has begun, `StationOptions` looks for the first stack of the backpack that another work takes. The press then names that unit, and the host sets the work and gives it.
- **The hold** is the work, for as many players as the definition says, or at a station that works alone the loading.
- **The options,** in this order: take the product stack, load everything (only where the hold is the work), one for each work, take an ember. A station with one work has none for it.
- **Setting the work** (`StationJobs.SetWork`, never at the bench) is refused while a job has begun. Whatever the new work does not take in the same slot is dropped beside the station. Works that share an ingredient have it in the same place, so that it stays; a test checks it. Two do not. The materials of modifiers lie in the second and the third slot, and come out where the new work has no use for them there; and a pixie lies behind the essence that it becomes a nixie with, but where helpers are merged nothing lies before it. Setting the work that is set already changes nothing.
- **Beside the station** is a point on the prefab, in front of it. What slides off its input lands there too, because it is the place its inventories name for their slots.

---

## Works

- `AbstractStationWork.Accepts(unit, slot)` and `StationIngredient.Matches(unit)` are pure. A unit fits an ingredient that names its material under exactly its conditions ([Items › Material Conditions](../Inventory/Items.md#material-conditions)), and is a lump exactly where the ingredient asks for one. A condition is asked for by the name of the material that has it, such as the Glowing Ingot.
- **The kinds of work.** `Make(input, quality)` works out what a job gives from what lies in the input:

  | Class | Gives |
  | --- | --- |
  | `MaterialWork` | A fresh unit of its product; of one that comes in stocks, as a Turned Shaft does, a unit with the stock of the first ingredient ([_Crafting_Module › Parts](../Crafting/_Crafting_Module.md#parts)). Softening a lump is one too |
  | `ComponentWork` | A component with the stock of the first ingredient and the Quality of the job ([Strikes](#strikes)) |
  | `WeaponWork` | The weapon joined from both ingredients ([The Bench](#the-bench)) |
  | `ConditionWork` | The unit of the first ingredient with the conditions it lays |
  | `ModifierWork` | The unit of the first ingredient with the modifier that the materials beside it give ([_Crafting_Module › Modifiers](../Crafting/_Crafting_Module.md#modifiers)) |
  | `HelperWork` | The helper that stands beside the one its last ingredient names: the nixie of a pixie, or of two equal helpers the one of the next tier |

- **Whoever asks a work** does not ask for its kind: what only some kinds have (`IsStruck`, `HasPreview`, `SlotKeyOf`, `RefusalFor`) has a plain answer in the base. The kind itself is asked for where one kind alone is meant: whether a station is a bench, and by the words and the marker for the modifier.
- **`ModifierWork`** has a list of `ModifierDefinition`s and knows which part of a weapon the station means (`IntoPayload`). Its first ingredient is the components the station makes and every weapon that has one. The materials are not stored with it: they follow from the modifiers. Its input takes a material only while a component or a weapon lies there (`Accepts(unit, slot, input)`), so an ingot in the backpack does not turn an empty anvil to modifiers.
- **A modifier of two materials:** the one in the second slot says which modifier it is, and the third slot takes only what that one needs beside it.
- **A slot that a job may take nothing from:** `IngredientAt(slot, input)` says what a job takes from a slot beside what lies in those before it, or null for nothing. The base answers with the ingredient, `ModifierWork` for its third slot by the modifier. Whether all units are there, what is used up, the marker and [what can be made](#what-can-be-made) ask it. What lies there unused stays for a later part.
- **Why a modifier does not go in** is a reason to stand still like the others: `PartFull` and `CarriesIt`.
- **The verb of a work is its own** (`MakeKey`, `MakesKey`), because a modifier is worked in and not made.
- **What a work builds on first use** (a text key, the materials of `ModifierWork`) it forgets in `ForgetBuilt`, which `StationDefinition.OnValidate` calls: Unity keeps the object of a work when its data changes.
- `HasUnits(input)` tells whether all units of one job lie there.
- `HasRoom(input, output)` tells whether the output takes what a job gives. It is asked every frame, so it compares and makes no unit.
- **What a work goes by** (`NameKey`) is its product, the condition that it lays, or "a modifier".
- **An ingredient can ask for a condition its material has no name for:** `Conditions` of the ingredient. So a Blade is made of any blade metal that is Hot, though only the hot Iron Ingot has a name.
- **A choice** is an ingredient with several items. Its slot holds one stack, so a job never mixes them.

### Works the Team Knows

Design: [M_Research › What a Research Unlocks](../../GDD/02_Systems/Progression/M_Research.md#what-a-research-unlocks).

- **`KnownWorks` is the one place that answers** whether the team knows a work or a modifier. It asks the `ResearchTree` by ID ([_Progression_Module › Research](../Progression/_Progression_Module.md#research)).
- **A work says only what it makes** (`ProductIds`), and which modifier a unit in a slot belongs to (`ModifierOf`). Neither a work nor a `ModifierDefinition` knows that there is a tree.
- **Whoever offers a work or puts a unit in asks it:** the options of a station, the press that sets a work, the filter of the input, and what can be made. So a station never takes the material of a modifier that is not researched, and with no modifier researched the work that fits them in is not offered.
- **A research that is done** tells every input that its filter has changed, so a prompt, a window and an imp see it at once.
- **Whether a station may be built** is not its business: [_Building_Module › Building](../Building/_Building_Module.md#building).

---

## Jobs

`StationJobs` has the work a station is set to and the job that has begun. It knows no player and no hold: the station tells it when a job begins and ends by hand. It gets the slots of the station when it is opened, and asks for the tray and the hearth when it needs them: the tray has no slots yet by then, and PurrNet takes every field of a module type for a module of its own ([Dependency_Injection › Selected](../Core/Dependency_Injection.md#selected-approach-a--inject-in-onearlyspawn-from-the-objects-scene-scope)).

- **`Stall`** says why no job can begin, as a `BlockedReason` that the prompt and the marker both show: `OutputFull`, `TrayFull`, `NoFire` or `UnitsMissing`, in the order of the design ([_Processing_System › When Something Stops](../../GDD/02_Systems/Processing/_Processing_System.md#when-something-stops)). It is `None` while a job has begun, and when one can begin. Every peer works it out from replicated state.
- **Beginning:** the product is worked out and stored in a `SyncVar`, and only then the units of the recipe are used up with `InventoryTransfer.UseUp`, from the last slot to the first, because what one gives can follow from those before it. The stored product is what says that a job has begun, so the changes of the slots that follow begin no second one.
- **Finishing:** the leftover goes onto the tray and the product into the output with `InventoryTransfer.Create`, the hearth burns one job, and only then the stored product is cleared and the next job looked for.
- **A leftover that drifts** is not in the data: smoke is gone as it rises.
- **Without a player:** `StationRunner` begins the jobs and fills their bars, at a station that works alone (`MaxPlayers` of the definition is 0) and at one with an [imp](#imps). A next job is looked for whenever a slot of the input, the output, the fuel, the seat or the tray changes, and when the work is set.
- **By hand:** `BeginHold` begins the job, if none has begun. At a full bar `CompleteHold` calls `StationJobs.CompleteBar`, which finishes it, and begins the next one, and where none can begin the station ends the hold for everybody (`NetworkHold.EndAll`). Both are calls into `StationJobs`; the hold stays with the station.
- **The bar** is one for each job, whoever fills it (`StationJobs.GetBar`, a `NetworkBar` of [_Interaction_Module › Holds](../Interaction/_Interaction_Module.md#holds)). The hold of a player and the runner only say how fast. `Progress01` of the station is that of the bar, and of a component the share of its strikes.

---

## Strikes

Design: [M_Processing_Mini_Game](../../GDD/02_Systems/Processing/M_Processing_Mini_Game.md).

- **A work is struck when it makes a component** (`IsStruck` of `ComponentWork`). Its time is shared among the strikes, so one bar of the hold is one strike.
- **The hold tells the station of a strike** in one of two ways ([_Interaction_Module › Struck Holds](../Interaction/_Interaction_Module.md#struck-holds)): the player let go at some height of the bar, or the bar was full.
- **`StrikeRules.Judge(height, settings)`** says what letting go was: `None` before the hammer is up, else `OffBeat`, `Good` or `Perfect`. A full bar is `Plain`. `StrikeRules.ChangeOf` is what each does to the Quality.
- **`StationJobs.Strike(result)`** counts the strike and changes the Quality of the product that the job has stored already. The last one finishes the job as a full bar does elsewhere. `BarSeconds` and `CompleteBar` say how long one bar of the work is and what a full one does, so whoever works a station without a hold needs no more than these.
- **Replicated** besides the product are the number of strikes made and the last result, for the bar and for a player who goes on with the job of another.
- **`Progress01`** of the station is the share of the strikes that are made, because the bar of the hold begins anew with each.
- **The host trusts the height** a client sends: it is what the player saw. The host does not check a character's movement either ([_Movement_Module › Networking](../Movement/_Movement_Module.md#networking)).

---

## The Bench

Design: [M_Assembly](../../GDD/02_Systems/Crafting/M_Assembly.md).

- **The assembly bench is a `Workstation`** whose works all give a weapon (`StationDefinition.IsBench`): Hilt + Blade, Short Shaft + Core, Long Shaft + Core. Foundation and payload have the same slot in all three.
- **Its parts say its work,** so it is worked out and not stored: the first work that takes all that lies there (`StationDefinition.FindWorkFor`), or while a job runs the one that gives its product. Every peer does so from the slots. The input takes what goes together with what lies there for any of its works, so that a Core can become a wand or a staff, and during a job only what the running work needs.
- **Two parts with modifiers of one group** do not go together (`WeaponRules.CanJoin`). The filter of the input asks it, so such a part is never on the bench.
- **Its options button opens its window** at once ([Windows](#windows)), in place of every other option.
- **Which two parts go together** says one method, `WeaponWork.Accepts(unit, slot, input)`: whether a slot takes a part beside what lies there. The filter of every station asks its work this way.

## Windows

Design: [UI_Station_Window](../../GDD/05_UI/Screens/UI_Station_Window.md).

- **`StationDefinition.HasWindow`** says which stations have one: the bench, and every station with a work that works modifiers in. It follows from the works and is no data of its own.
- **`StationOptions.OpenOption`** opens it, a local option. At the bench it is the only one on the options button, elsewhere a row of the list, whatever the work.
- **A move in the window** goes the way of one at a storage ([_Interaction_Module › Storages](../Interaction/_Interaction_Module.md#storages)): the station is an `ISlotWindow` over its input. At a station without a window there are no slots to show, and the host refuses a move there.
- **The filter follows the work,** and no slot tells when that changes. So `StationJobs` has the input tell it (`SlotInventory.OnFilterChanged`): on every peer, when the work is another one and when a job begins or ends. A strike changes the product of the job too, but not what the input takes, and tells nothing.
- **The window sets no work.** What goes in is what the filter of the input takes. If a click could set another work, a click on the wrong stack could throw out what lies in the station.
- **`Workstation.Preview`** is what the work would make of the input: the weapon of two parts, or the component or weapon with its modifier. While such a job runs it is the unit that is being made. Every peer works it out when it is asked for, once for each change of the input or the work. The marker asks for it at the bench only.

---

## Fires

- `StationFire` says which of the fires of the design a station has: none, its own, a living coal, a hearth. The station needs its fire to begin a job only where it is a hearth.
- `Hearth` is a `NetworkModule` with the fuel as an inventory of its own, and two replicated values: the jobs that are left of the piece that burns, and the tick at which the glow ends. It burns while jobs are left. It glows while none are left and that tick has not come. Otherwise it is dark.
- **It is the filter of its fuel:** the first slot takes Charcoal, the second an ember while the hearth is dark.
- **The hearth hears of its own fuel.** The host checks the fuel when one of its slots changes and when a piece has burned down. An ember is used up and starts a glow. Charcoal is used up, one unit, when no job is left and the hearth glows.
- **A new hearth** has the jobs of one piece from the start.
- **Taking an ember** is an option of a station whose fire burns (`HasLitFire`): a hearth that burns, an own fire while a job runs, a living coal always. `InventoryTransfer.Create` makes the ember in the backpack, where its clock starts.

---

## Imps

Design: [M_Material_Processing › Imps](../../GDD/02_Systems/Processing/M_Material_Processing.md#imps). How an imp is set and taken off: [_Transport_Module](../Transport/_Transport_Module.md#the-helpers-mode).

- **`ImpSeat`** is an inventory with one slot, opened at every station that wants hands and is no bench (`StationDefinition.HasImpSeat`). Its filter takes an imp only while none sits there, because a stack of them would fit into the slot.
- **`Pace`** is the value of the tier in `ProcessingSettings.ImpPaces`, or 0 while nobody sits there. `StationRunner` takes a station that works alone for one with a pace of 1, so both are the same path.
- **A bar** takes `StationJobs.BarSeconds` divided by the pace. When it is full the runner calls `CompleteBar`, as the hold does, so a strike of an imp is a Plain one.
- **Who works goes back and forth without loss,** because what is done belongs to the bar of the job:
  - A player begins to hold: `StationRunner.Rest` stops the bar, and the hold fills it from there.
  - Nobody holds any more: the bar is kept, and the imp goes on with it after its rest. So the rest has to be shorter than a bar is kept; a test holds the two settings to it.
  - The imp is taken off: the bar stops and is kept for a player in the same way.
  - At a struck hold the player's bar is that of the hold and begins at nothing, because the moment to let go is theirs. The imp's share waits in the bar of the job, is kept as long as any, and is gone with the next strike.
- **While it rests** the host looks with every tick whether it may go on, and only then.

---

## Lines

What a line asks a station ([_Transport_Module › Sending](../Transport/_Transport_Module.md#sending)). The station knows no line; it answers for a unit.

- **Now:** whether it takes a unit says the filter of its input and its fuel, as for a player.
- **At once** (`Workstation.BeginsWith`): whether a job begins by itself as soon as a unit like this comes. Something has to work there without a player and not rest, and the unit has to be all that a job waits for (`JobCheck.WaitsOnlyFor`): it is added to a copy of the input, which is asked the same questions as for `Stall`.
- **Ever:** what any work of a `StationDefinition` can give, leave on the tray and take. Each kind of work says for itself what it can give (`AbstractStationWork.CanGive`).

---

## Saving

A station is a part of its piece ([_Building_Module › Saving](../Building/_Building_Module.md#saving)), and the assembly bench one of a `SavedObject`; `StationSaver` writes it.

- **Saved are** the work by its `WorkId`, which is unique at its station and never changes; the input, the output, the fuel and the seat; of a job that has begun what it gives, its strikes and how full the bar is; of the fire the jobs and the glow that are left. The leftover tray is a storage and a part of its own.
- **It is restored in this order:** work, job, fire, output, fuel, input, imp. The work is the filter of the input, a job that has begun lets no second one begin, and a fire that burns takes no fuel. `StationRunner.WaitForNextTick` keeps the station from beginning anything meanwhile, because its tray may come after it.
- **A work that the station does not have any more:** what lay there for it lies beside the station.

---

## What Can Be Made

Design: [M_Commission_Criteria › Only What the Team Can Make](../../GDD/02_Systems/Orders/M_Commission_Criteria.md#only-what-the-team-can-make).

- **`MakeableUnits`** works out what comes of some raws with some works and modifiers, step by step, until nothing new comes. Orders asks it for the weapons and the modifiers ([_Orders_Module › What the Team Can Make](../Orders/_Orders_Module.md#what-the-team-can-make)).
- **It asks the works themselves:** it lays the units it has into an input and has the work make its product, as a job would. So a new recipe or a new kind of work needs nothing here, and conditions, stocks and leftovers are right by themselves.
- **Modifiers are not combined:** a work that works one in adds its modifier to what can be made, where its material can be, and no unit that carries it. Every component takes every modifier ([M_Weapon_Modifiers › Carrying Modifiers](../../GDD/02_Systems/Crafting/M_Weapon_Modifiers.md#carrying-modifiers)).
- **`WorkshopStations`** knows which stations stand: each `Workstation` adds itself as it spawns and takes itself off as it goes, on every peer. It has the `MakeableUnits` of their works that the team [knows](#works-the-team-knows), the modifiers it knows and the raws of the tiers it has reached. It works them out when somebody asks, and anew only when one of these is not as it was the last time, because it takes some milliseconds.
- **Fires and clocks do not count:** it takes for granted that a hearth is lit and that nobody lets a material fade.

---

## Data

| Definition (SO) | Field | Supplied by |
| --- | --- | --- |
| `StationDefinition` of the bench | Its works and their time | [M_Assembly › Foundation and Payload](../../GDD/02_Systems/Crafting/M_Assembly.md#foundation-and-payload), [Crafting › Assembly](../../GDD/06_Balancing/Crafting.md#assembly) |
| `StationDefinition` | `StationId`, which works it has | [_Prop_List › Stations](../../GDD/03_Entities/Props/_Prop_List.md#stations) |
| `StationDefinition` | `VerbKey`, `MaxPlayers`, `Fire`, `Seconds` of its works | [Processing › Stations](../../GDD/06_Balancing/Processing.md#stations), [Lumps](../../GDD/06_Balancing/Processing.md#lumps) |
| A work that makes a material | `Ingredients`, `Product`, `Leftover` | [_Item_List › Made Materials](../../GDD/03_Entities/Items/_Item_List.md#made-materials) |
| `ComponentWork` | `Ingredients`, `Product` | [_Item_List › Components](../../GDD/03_Entities/Items/_Item_List.md#components) |
| `ConditionWork` | `Lays` | [M_Material_Processing › Which Stand Lays What](../../GDD/02_Systems/Processing/M_Material_Processing.md#which-stand-lays-what); what the Ember Stand takes: [_Item_List › Blade Metals](../../GDD/03_Entities/Items/_Item_List.md#blade-metals) |
| `ProcessingSettings` (`Settings_Processing`) | `JobsPerCharcoal`, `GlowSeconds` | [Processing › Fires](../../GDD/06_Balancing/Processing.md#fires) |
| `ProcessingSettings` | `ImpPaces`, `ImpRestSeconds` | [Processing › Imps](../../GDD/06_Balancing/Processing.md#imps) |
| `ProcessingSettings` | The strikes: their number, the base Quality, what each changes, the zones | [Processing › Strikes](../../GDD/06_Balancing/Processing.md#strikes) |
| `InventoryDefinition` (`Inventory_Station_Leftovers`) | One slot, with `Filter_AnyItem`: only the station puts anything on the tray | [M_Material_Processing › Leftovers](../../GDD/02_Systems/Processing/M_Material_Processing.md#leftovers) |

- **The station definitions are written by a script** (`Scripts/Editor/Stations/StationBuilder.cs`, menu **Armotheca › Build › Stations**) from the table `StationTable.cs`, as the items are ([Items › Data](../Inventory/Items.md#data)). A station is changed in the table and in the docs, never in an asset. `StationListTests` hold the two together.
- **The ID of a station,** in code and in asset names, is its name in PascalCase without spaces: `CinderKiln`, `EmberheartForge`.
- **The name of a station** is the text of the key `station.<StationId>`. The builder writes the names of the table as `Texts_Stations.txt` ([_Core_Module › Texts](../Core/_Core_Module.md#texts)).
- **The input, the output and the fuel have no asset:** their slots, filters and held clocks follow from the works and from the design, and none of them is a value to tune.
- **The prefabs** `PF_Station_<StationId>` are white blocks, in the base shape of the station's kind. They are made by hand or by a one-off script.

Runtime state: the work, the job and the fire of each station, on the host and replicated ([Saving](#saving)).

---

## Networking

- **Authority:** the host. A player's intent is always an option of the target ([_Interaction_Module › Networking](../Interaction/_Interaction_Module.md#networking)), the choice of a work included, so a station has no RPC.
- **Replicated state:** the place of the work in the list; the product of the job that has begun, or nothing; the bar of the job; the slot of the imp; the inventories; the hold; the strikes made and the last result; of the hearth its jobs and the end of its glow.
- **Two players at once:** each work has an option ID of its own, so of two players who choose at the same moment the later one decides, and neither undoes the other by accident.
- **Late join:** a joiner gets all of it with the object.
- **Disconnect:** the hold frees the place of the leaver ([_Interaction_Module › Holds](../Interaction/_Interaction_Module.md#holds)). A job that has begun stays, and another player goes on with it.
- **Bandwidth:** a bar sends its beginning, its end and every change of who works, and nothing in between.

---

## Events

A station raises no events. Its inventories do: `SlotsView` hears of every slot, and the window also of the filter ([Windows](#windows), [_Inventory_Module › Events](../Inventory/_Inventory_Module.md#events)).

Whoever shows anything else of a station compares it with what is shown, once per frame and without allocating: the marker ([_UI_Module › Station Marker](../UI/_UI_Module.md#station-marker)) and `FireView`, which shows the flame. The reason is the progress: it is counted from the clock, so no message tells of it.

---

## Adding a Station

1. **Its rows in the docs:** kind and products, recipes, time, work and fire ([Data](#data)).
2. **Its row in `StationTable.cs`,** then **Armotheca › Build › Stations**, which writes its name too.
3. **Its prefab** `PF_Station_<StationId>`: the body, a collider on the layer `Interactable` on the object of the `Workstation`, one place for each slot of the input, the output and the fuel, where hands are wanted one for the imp, the point beside it, the marker, a flame where the station has a fire, and a leftover tray where a work leaves something.
4. **Make it a piece** ([_Building_Module › Data](../Building/_Building_Module.md#data)). The point beside it lies in the cell in front that is kept free, so that nothing is built on what slides off.
5. **Generate** on `Settings_NetworkPrefabs`.

---

## Unity C# Reference Code

No other module implements or derives from a type of this one, so nothing is listed. The files, with their path from `Assets/_Project/Scripts`:

| File | What it holds |
| --- | --- |
| `Processing/Data/StationDefinition.cs` | What a station is: its ID, its works, who does them, its fire |
| `Processing/Runtime/WorkshopStations.cs` | The stations that stand, and what the team can make with them |
| `Processing/Runtime/KnownWorks.cs` | Which works and modifiers the team knows |
| `Processing/Domain/MakeableUnits.cs` | What can be made of some raws with some works |
| `Processing/Data/AbstractStationWork.cs`, `StationIngredient.cs` | What all works share: a recipe with its time, and which units fit; one ingredient of it |
| `Processing/Data/AbstractProductWork.cs`, `MaterialWork.cs`, `ComponentWork.cs`, `WeaponWork.cs` | The works that make something new |
| `Processing/Data/ConditionWork.cs`, `ModifierWork.cs` | The works that change the unit that goes in |
| `Processing/Data/HelperWork.cs` | The work that makes a helper out of helpers: a nixie, and merging |
| `Processing/Data/StationFire.cs` | The four answers to which fire a station has |
| `Processing/Domain/StrikeRules.cs`, `StrikeResult.cs` | How well a strike was timed, and what it does to the Quality |
| `Processing/Data/ProcessingSettings.cs` | The type of the asset `Settings_Processing` |
| `Processing/Runtime/Workstation.cs` | The station as a target: its inventories and views, its hold, and what an option does |
| `Processing/Runtime/StationJobs.cs` | The work a station is set to and the job that has begun: when one begins and ends, and why none does |
| `Processing/Runtime/JobCheck.cs` | Whether a job can begin, with what lies there or with one unit more, and why not |
| `Processing/Runtime/StationRunner.cs` | What fills the bars without a player: a station that works alone, and an imp |
| `Processing/Runtime/ImpSeat.cs` | The place for an imp, and how fast the one there works |
| `Processing/Runtime/StationSaver.cs` | A station as it is saved, and back |
| `Processing/Runtime/JobPreview.cs` | What a job would give, worked out once for each change |
| `Processing/Runtime/StationOptions.cs` | What a station offers a player, and the IDs of its own options |
| `Processing/Runtime/Hearth.cs` | The fire that burns Charcoal: the fuel, the jobs that are left, the glow |
| `Processing/View/FireView.cs` | The flame that shows while a fire burns |
| `Processing/ProcessingSessionInstaller.cs` | Registers in the session scope: `ProcessingSettings`, `KnownWorks`, `WorkshopStations` and `StationSaver` |
| `Processing/AssemblyInfo.cs` | Lets the EditMode tests refresh a hearth and run a station tick by tick |
| `Processing/Armotheca.Processing.asmdef` | The assembly of the module; references Core, Inventory, Interaction, Crafting, Progression, PurrNet and VContainer |
| `Editor/Stations/StationTable.cs` | Every station that is in the game, as a table |
| `Editor/Stations/StationRow.cs`, `WorkRow.cs`, `IngredientRow.cs` | The rows of the table and the methods that make them |
| `Editor/Stations/StationBuilder.cs` | Writes the definitions and the names from the table |

---

## Testing Notes

- **EditMode (`StationWorkTests`),** with the stations of the game: the two materials of a modifier, in their order, one missing and a wrong one; a slot takes its own ingredient only, under exactly the conditions of its name; a seal does not matter; a choice; a lump only where one is asked for; when all units of a job are there; what a job gives, also where a condition is laid; the first work that takes a unit.
- **EditMode (`MakeableUnitsTests`):** the weapons and modifiers that come of the stations of the game, by name; nothing without raws; no wand without a Spirit Stand.
- **EditMode (`KnownWorksTests`):** which works and modifiers are known before and after a research, and what a station offers and takes then.
- **EditMode (`StrikeRulesTests`):** what letting go is at each border of the zones, and what each strike does.
- **EditMode (`BenchTests`):** what the bench takes with each part on it, and with a modifier of the same group; that it follows its parts, also those put in during a job; a part taken back.
- **EditMode (`HearthTests`),** without a network: a dark hearth takes Charcoal and waits for an ember; an ember alone makes it glow; what fuel it takes and when; a piece lasts for its jobs and the next one follows; one that runs empty glows for its time.
- **EditMode (`StationJobsTests`),** without a network: of several reasons to stand still the first in the order of the design; a job uses its units up as it begins and remembers what it gives; one that is done gives product and leftover and burns in the hearth; none begins while one has begun; what another work does not take lands beside the station.
- **EditMode (`StationRunnerTests`),** without a network: the pace of each tier; an imp goes on from job to job, waits and goes on when units come; its parts are Standard; it rests while a player holds and a moment after; what is done of a bar goes both ways; it is taken off in the middle of a job; it works a modifier in.
- **EditMode (`HelperWorkTests`):** the nixie of each pixie, merging two of each, and what is refused.
- **EditMode (`StationListTests`):** the definitions against the design, read from the docs: which stations are in the game, their products, recipes, times, hands and fires, the blade metals, the values of a fire. Works that share an ingredient have it in the same slot, and none lays a fading condition on a unit that has one. Skipped where the docs do not lie beside the game.
- **EditMode (`StationContentTests`):** every definition has one prefab, with a place for every slot, the point beside it in the free cell in front, a flame exactly where it has a fire, and a tray exactly where something is left over; its words have texts, and its options fit into the list.
- **EditMode (`StationWordsTests`):** what the marker and the list say.
- **PlayMode (`StationTests`):** a host alone, with real key presses: the chain from ore to a Forged Head; the kiln loaded by a hold, working alone and emptied by the options; a hold that goes on from job to job, and a job that was let go; what cools on the anvil slides off; an empty maw follows what is given, a work chosen from the list, and what then comes out; the work stays while a job has begun; Charcoal shared by recipe and fire, and a full tray; Molten Steel cast in time and a lump melted again; a hearth that went dark, lit with an ember of the forge.
- **PlayMode (`StrikeTests`):** a Blade in three strikes in the zone, one by just holding, and what is no strike: letting go early, a roll, a screen.
- **PlayMode (`AssemblyTests`, `StationScreenTests`, `ModifierTests`):** from the raws to a sword in its slot; the window of the bench; at the anvil the second of two swords picked in the window, taken back and given again, and the preview of its modifier; a modifier worked into a finished sword.
- **PlayMode, second process (`TwoPlayerInventoryTests`):** a guest makes a Hilt and joins a sword, and the host has the same units; a guest chooses a work from the list and does a job of it; a guest who joins late sees the work, the job, the fire and the slots of every station as the host does.
- **Not tested:** two players at one station in a running game; a station that is worked while its host's clock and the guest's differ.

---

## Waits for Later Steps

What the module holds on `master` and not here ([Rebuild_Plan](../../Development_Phases/Rebuild_Plan.md#the-order)); what the design waits for: [M_Material_Processing › Waits](../../GDD/02_Systems/Processing/M_Material_Processing.md#waits-for-later-steps).

- **An ingredient that names a class** (any liquid, whatever fades, any frozen liquid): with the Frost Stand, the Ward Stand and the Thaw Font.
- **Sound, light and movement of a station:** with Feedback.
