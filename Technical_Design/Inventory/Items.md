---
id: Items
type: topic
module: Inventory
status: Draft
---

# Items

> **Module:** [_Inventory_Module](_Inventory_Module.md) · **Design:** [M_Item](../../GDD/02_Systems/Inventory/M_Item.md) · [M_Item_Conditions](../../GDD/02_Systems/Inventory/M_Item_Conditions.md) · [_Item_List](../../GDD/03_Entities/Items/_Item_List.md)

**Contents:** [Problem](#problem) · [Class Diagram](#class-diagram) · [Technical Specifications](#technical-specifications) · [Architecture](#architecture--implementation-approaches) · [Items and Units](#items-and-units) · [Stacks](#stacks) · [Material States](#material-states) · [Material Containers](#material-containers) · [Material Conditions](#material-conditions) · [Clocks](#clocks) · [Mishaps](#mishaps) · [Data](#data) · [White-Block Shapes](#white-block-shapes) · [Networking](#networking) · [The Item Table](#the-item-table) · [Reference Code](#unity-c-reference-code) · [Testing Notes](#testing-notes) · [Waits for Later Steps](#waits-for-later-steps) · [Open Technical Questions](#open-technical-questions)

## Problem

Every system reads items: what a unit is, which state a material is in, what it is kept in, which conditions lie on it and when its clock ends. This topic gives that one shape in code, so that no module says anew what an item is. It covers the item itself and nothing about where a unit is.

It has to honour:

- the kinds of items, the unit and the stack ([M_Item › Items](../../GDD/02_Systems/Inventory/M_Item.md#items), [Units](../../GDD/02_Systems/Inventory/M_Item.md#units), [Stacks](../../GDD/02_Systems/Inventory/M_Item.md#stacks));
- the eight material states, Shaped and Shapeless ([M_Item › Material States](../../GDD/02_Systems/Inventory/M_Item.md#material-states));
- the material containers ([M_Item › Material Containers](../../GDD/02_Systems/Inventory/M_Item.md#material-containers));
- the four material conditions, the one clock of a unit and of a stack, and the mishaps ([M_Item_Conditions](../../GDD/02_Systems/Inventory/M_Item_Conditions.md));
- the lengths of the clocks and the stack sizes ([Inventory](../../GDD/06_Balancing/Inventory.md));
- the items of the game ([_Item_List](../../GDD/03_Entities/Items/_Item_List.md)).

---

## Class Diagram

Simplified, in two parts: what a unit and an item are, and the rules that work on them. The white-block looks, the test table and the rows of the editor's table are not drawn.

- **Members:** each is shown with its type, and a method with what it returns; what a method gives back besides is an `out` parameter. The rules also take the catalog, which the signatures leave out.
- **Arrows:** inherits (a base class), implements (an interface), contains (a field of that type), holds many (a list of them), creates (makes values or assets of that type) and uses (calls it or takes it as a parameter). `IEquatable`, which both values implement, is left out.

### Values and Definitions

```mermaid
classDiagram
    direction LR

    class ItemValue {
        <<struct, Core>>
        ItemId : string
        Category : ItemCategory
        Conditions : MaterialConditions
        IsLump : bool
        ClockEndsAt : uint
    }
    class ItemStack {
        <<struct, Core>>
        Unit : ItemValue
        Count : int
    }
    class ItemDefinition {
        <<asset, Core>>
        ItemId : string
        Category : ItemCategory
        StackSize : int
        State : MaterialState
        IsRaw : bool
        Bursts : bool
        Drifts : bool
        PlainId : string
        Conditions : MaterialConditions
        Look : ItemLook
        NewUnit() ItemValue
    }
    class ItemCatalog {
        <<asset, Core>>
        Items : IReadOnlyList~ItemDefinition~
        Hash : uint
        TryGet(itemId, out definition) bool
        FormOf(unit) ItemDefinition
    }
    class MaterialSettings {
        <<asset, Inventory>>
        HotSeconds : float
        ColdSeconds : float
        ChargedSeconds : float
        PasteSetsSeconds : float
        MoltenSetsSeconds : float
        SmokeSeconds : float
        EmberSeconds : float
    }
    class ItemBuilder {
        <<static, Editor>>
        Build() string
    }
    class ItemTable {
        <<static, Editor>>
        Rows : ItemRow[]
    }
    class ScriptableObject {
        <<Unity>>
    }
    class IPackedAuto {
        <<interface, PurrNet>>
    }

    ScriptableObject <|-- ItemDefinition : inherits
    ScriptableObject <|-- ItemCatalog : inherits
    ScriptableObject <|-- MaterialSettings : inherits
    IPackedAuto <|.. ItemValue : implements
    IPackedAuto <|.. ItemStack : implements

    ItemStack *-- ItemValue : contains
    ItemCatalog o-- ItemDefinition : holds many

    ItemDefinition ..> ItemValue : creates
    ItemBuilder ..> ItemDefinition : creates
    ItemBuilder ..> ItemCatalog : creates
    ItemBuilder ..> ItemTable : uses
```

### Rules

The four boxes without members are those of the first part.

```mermaid
classDiagram
    direction LR

    class MaterialRules {
        <<static, Inventory>>
        TryGetState(unit, out state) bool
        IsFrozen(unit) bool
        Drifts(unit) bool
        ShapeOf(unit) MaterialShape
        ContainerOf(unit, loose) MaterialContainer
        Matches(unit, itemId, conditions) bool
        Lay(unit, laid) ItemValue
        Soften(unit) ItemValue
    }
    class ClockRules {
        <<static, Inventory>>
        KindOf(unit) ClockKind
        RunningKindOf(unit) ClockKind
        FadingOf(unit) MaterialConditions
        Start(unit, settings, clock) ItemValue
        SetOff(unit, endsAt) ItemValue
        Clear(unit) ItemValue
        Settle(unit, out rest) ClockOutcome
    }
    class StackRules {
        <<static, Inventory>>
        SizeOf(unit) int
        RoomFor(unit, stack) int
        Join(into, from, out left) ItemStack
        Take(stack, count, out left) ItemStack
        Settle(stack, out rest) ClockOutcome
    }
    class UnitMaterial {
        <<internal struct, Inventory>>
        IsKnown : bool
        State : MaterialState
        IsFrozen : bool
        Drifts : bool
        Bursts : bool
        Of(unit) UnitMaterial
    }
    class WhiteBlockItemPresenter {
        <<view, Inventory>>
        CreateVisual(unit, parent, loose) GameObject
    }
    class ItemValue {
        <<struct, Core>>
    }
    class ItemStack {
        <<struct, Core>>
    }
    class ItemCatalog {
        <<asset, Core>>
    }
    class MaterialSettings {
        <<asset, Inventory>>
    }

    MaterialRules ..> ItemValue : uses
    MaterialRules ..> UnitMaterial : uses
    MaterialRules ..> ClockRules : uses
    ClockRules ..> ItemValue : uses
    ClockRules ..> UnitMaterial : uses
    ClockRules ..> MaterialSettings : uses
    StackRules ..> ItemStack : uses
    StackRules ..> ClockRules : uses
    StackRules ..> ItemCatalog : uses
    UnitMaterial ..> ItemCatalog : uses
    WhiteBlockItemPresenter ..> MaterialRules : uses
    WhiteBlockItemPresenter ..> ItemCatalog : uses
```

---

## Technical Specifications

- **A unit is a value.** It is compared and replicated everywhere, so it stays flat, small and immutable.
- **Rules are pure.** They take a unit, the catalog and, where time matters, the settings and the host clock, and give a unit back. They hold no state and read no time of their own.
- **Enums that are stored or replicated** give every value an explicit number, and a number in use never changes ([Code Style §4](../../Guidelines/Code_Style.md#4-what-is-stored-or-sent)).
- **IDs are strings.** The 16-bit wire ID of [Data_Architecture §3](../Architectures/Data_Architecture.md#3-identity-and-the-definition-catalog) can replace them later in one place.

---

## Architecture & Implementation Approaches

### Selected: Approach A — A unit is a value, an item is a definition

**Key statements**
- A unit is one `ItemValue`: its item ID, its category, and for a material its conditions, whether it is a lump, and the tick at which its clock ends.
- An item is an `ItemDefinition` in `ItemCatalog`: what every unit of it shares, such as its material state.
- A stack is one `ItemStack`: a unit and a count. Every unit of a stack is that one value, so the stack's one clock is the clock of its unit, and a stack costs the wire one number more than a unit.
- Material state, material container and the Shaped or Shapeless side are read from a unit by `MaterialRules`; none of them is stored in the value.
- `MaterialRules` is the one place that lays a condition, and `ClockRules` the one that starts or clears a clock and settles a unit whose clock has ended. `StackRules` is the one place that joins and parts stacks.
- The definitions and the catalog are in `Armotheca.Core`, because a module below Inventory needs them: Networking compares the catalog of two peers. `ItemValue` and `ItemStack` are there because they are what is replicated, and the `Domain` of a module stays free of PurrNet. The rules and what they answer in are in `Armotheca.Inventory`.

**Key decisions**
- A condition can be laid on many materials, so conditions are data on the unit and not part of an ID.
- The design allows one timed thing per material, so one field for the clock is enough, and which property it ends follows from the unit.
- A material container follows from the state and from where the unit is, so storing it would only allow it to be wrong.
- Only a material has a state, conditions and a clock, so the value itself refuses them on every other unit: no caller can make a Hot helper.

### Rejected

- **Approach B — One item ID per named material:** heating, freezing and sealing would each need an ID per material, and a sealed or thawing copy of every one of them.
- **Approach C — A list of conditions with a timer each:** variable length on the wire and in every comparison, for a case the design excludes.
- **Approach D — A class per kind of item:** a unit would no longer be a value, and every slot and every RPC would carry a reference.
- **Approach E — A count inside `ItemValue`:** every rule of a unit would have to say what it does to a number of them, and a unit could no longer be taken for one.
- **Approach F — A stack as a list of units with a clock each:** the design gives a stack one clock, and a list would make every slot of variable length on the wire.
- **Approach G — A lump as a fifth condition:** the design has four, and everything that lists or matches conditions would have to leave the fifth out.

---

## Items and Units

- **`ItemValue`** is one unit, and `ItemValue.None` is no unit. What it holds, and that everything but the category and the ID stays empty on what is no material: [Reference Code](#unity-c-reference-code).
- **A unit is made by what it is.** `ItemDefinition.NewUnit()` gives a fresh unit of a definition, without a clock: a material, or a unit of the definition's own category.
- **A material with a name for one of its conditions,** such as a Glowing Ingot ([M_Item_Conditions › Where Conditions Are Used](../../GDD/02_Systems/Inventory/M_Item_Conditions.md#where-conditions-are-used)), is a definition that names its plain material (`PlainId`) and the conditions (`Conditions`). A unit of it carries the ID of the plain material and those conditions, so a Glowing Ingot whose heat is gone is an Iron Ingot without any step in between. `ItemCatalog.FormOf` finds the definition a unit goes by: the one with the most conditions that the unit has, else the plain one. The name and the look follow it; the state, the marks and the stack size are read from the plain material.
- **A unit is whole and has no identity of its own.** Two units with equal values are the same thing, which is why a stack needs only one value and a count.
- **An ID the catalog does not know** has no state, and every rule answers `None` for it.

---

## Stacks

Design: [M_Item › Stacks](../../GDD/02_Systems/Inventory/M_Item.md#stacks) and [M_Item_Conditions › The Clock of a Stack](../../GDD/02_Systems/Inventory/M_Item_Conditions.md#the-clock-of-a-stack).

- **`ItemStack.None`** is an empty slot, and there is no stack of no unit or of no units ([Reference Code](#unity-c-reference-code)).
- **`ItemValue.StacksWith(other)`** says whether two units can lie in one stack: everything of the value but the clock ([Clocks](#clocks)).
- **`StackRules.SizeOf(unit, catalog)`** is the stack size of the unit's item, and `RoomFor(unit, stack, catalog)` how many more units like it a stack takes: a whole stack where nothing lies yet, none where the units do not stack.
- **`StackRules.Join(into, from, catalog, out left)`** puts as many units of `from` on `into` as fit and gives the joined stack; `left` is what did not fit, as it was. Joining onto an empty stack is taking up to the stack size.
- **The joined clock** is worked out on the two `ClockEndsAt`, to the nearest tick. The average of two ends is the average of the time left, so the rule needs no "now".
- **Whoever joins makes the two clocks comparable first:** it settles a stack whose clock has ended, and starts or clears both clocks as the place they lie in asks. The rule averages the ends as they are; where only one of the two runs, the joined stack runs on that one. This duty is the clock service's ([_Inventory_Module › Waits](_Inventory_Module.md#waits-for-later-steps)).
- **`StackRules.Take(stack, count, out left)`** takes so many units out, or all there are.
- **`StackRules.Settle(stack, catalog, out rest)`** is `ClockRules.Settle` for every unit at once ([Mishaps](#mishaps)): the count stays, or nothing is left.
- **No rule makes a stack larger than its size or loses a unit.**
- **On the wire a stack is its count, and its unit only when the count is not 0** (`ItemStackPacker`), so an empty slot costs one byte. PurrNet writes a struct field by field otherwise, the empty unit's ID, clock and all, and a `SyncList` sends its whole list again after a change ([Network_Architecture §4](../Architectures/Network_Architecture.md#4-replication-primitives)).

---

## Material States

- **`MaterialRules.TryGetState(unit, catalog, out state)`** gives the state a unit is in now. It is the state of its definition, apart from two cases the design names: a lump and a frozen liquid are solids (`IsFrozen`). For what is no material it gives nothing.
- **`MaterialRules.ShapeOf(unit, catalog)`** says how a unit is moved, from the state. `MaterialShape.None` is for a flame, for a material that drifts, and for what is no material: how a weapon or a helper is moved is decided by what moves it, when that returns.
- **A material that drifts** ([M_Item › Shaped](../../GDD/02_Systems/Inventory/M_Item.md#shaped)) is the definition mark `Drifts`, asked with `MaterialRules.Drifts`.

---

## Material Containers

- **`MaterialRules.ContainerOf(unit, catalog, loose)`** gives what a unit is kept or carried in. A container of its own follows from the state alone. A vessel is given only when `loose` is true: the unit is carried or lies loose in a scene.
- **A view asks for the container when it shows a unit,** and no code creates, moves or removes one.

---

## Material Conditions

- **`MaterialRules.Lay(unit, conditions)`** lays conditions on a unit and takes off what they exclude ([M_Item_Conditions › Exclusions](../../GDD/02_Systems/Inventory/M_Item_Conditions.md#exclusions)); laid in one call, Cold stays. It stops the clock, because a condition is laid where the unit does not yet run.
- **`MaterialRules.Matches(unit, itemId, conditions)`** is what a recipe asks ([M_Item_Conditions › Where Conditions Are Used](../../GDD/02_Systems/Inventory/M_Item_Conditions.md#where-conditions-are-used)). A lump matches nothing until it is soft again.
- **A condition that fades** is taken off by `Settle` when the clock ends ([Mishaps](#mishaps)); nothing else takes one off, and nothing takes `Sealed` off.

---

## Clocks

- **One clock:** `ItemValue.ClockEndsAt` is an absolute host tick, and 0 means that no clock runs.
- **Which clock a unit has by itself** follows from the unit: a fading condition if it has one (`FadingOf`), else the clock of its state. `ClockRules.KindOf(unit, catalog)` gives it as a `ClockKind`.
- **No clock** in a Sealed unit, in a material that drifts and in what is no material. A lump no longer sets, so the only clock it can have is that of a condition that fades.
- **`ClockRules.Start(unit, catalog, settings, clock)`** gives a unit its clock at full length, from `MaterialSettings`. A clock that already runs goes on. A unit without a clock of its own comes back with none, so a clock that something else gave it is cleared.
- **`ClockRules.Clear(unit)`** stops it.
- **`ClockRules.RunningKindOf(unit, catalog)`** says what the clock that runs will do: `None` while none runs, `Bursting` for a unit that bursts, else the unit's own clock. A view that shows what is about to happen asks this one.
- **`ClockRules.Settle(unit, catalog, out rest)`** says what is left when a clock has ended ([Mishaps](#mishaps)).
- **Nothing calls `Start` and `Settle` in the game yet.** Who starts a clock, who holds it up and who notices that it ended belongs to the inventories ([_Inventory_Module › Waits](_Inventory_Module.md#waits-for-later-steps)). Until then the test table does it for a few units ([The Item Table](#the-item-table)).

---

## Mishaps

What `Settle` answers, as a `ClockOutcome` and the unit that remains:

| What ended | `ClockOutcome` | What `Settle` gives back |
| --- | --- | --- |
| A fading condition | `Changed` | The unit without that condition. A frozen liquid is a liquid again |
| A paste or a molten metal set | `Changed` | The unit as a lump: a solid |
| Bound smoke thinned out, an ember died | `Gone` | No unit |
| A unit that bursts, with a clock running | `Burst` | No unit |
| A clock that was not the unit's own, on a unit that does not burst | `Changed` | The unit as it is, without the clock |

- **A lump is put right by its maker:** `MaterialRules.Soften(unit)` makes it the paste or the molten metal it was, and touches nothing else of the unit.
- **A unit that bursts** is the definition mark `Bursts`. It has no clock of its own. `ClockRules.SetOff(unit, catalog, endsAt)` gives it the short one, and does nothing to any other unit; what sets a unit off and for how long is not built ([Waits](#waits-for-later-steps)).

---

## Data

| Definition (SO) | Field | Supplied by |
| --- | --- | --- |
| `ItemDefinition` | `ItemId`, `Category`, `State`, `IsRaw`, `Bursts`, `Drifts`, `PlainId` and `Conditions` of a material named for a condition | [_Item_List](../../GDD/03_Entities/Items/_Item_List.md) |
| `ItemDefinition` | `StackSize` | [Inventory › Stack Sizes](../../GDD/06_Balancing/Inventory.md#stack-sizes) |
| `ItemDefinition` | `Look` | Technical: the white block a unit is shown as ([White-Block Shapes](#white-block-shapes)) |
| `ItemCatalog` | The definitions, in the order of the list | The editor script |
| `MaterialSettings` | The length of each clock | [Inventory › Clocks](../../GDD/06_Balancing/Inventory.md#clocks) |

- **The definitions are written by an editor script,** **Armotheca › Build › Items** (`ItemBuilder`), from one table in code, `ItemTable`: a row per item, in the order of the list. It writes an asset `Item_<ID>` for every row, the catalog `Catalog_Items`, and the names as `Texts_Items.txt`, and it deletes the asset of a row that is gone. An item is added or changed in the table, never in an asset.
- **A row says only what does not follow:** the ID is the name of the list in one word (`IronIngot`, `StarSteel`), a name for a material with a condition takes state, look and stack size from its plain row, what is no solid needs no look of its own, and the stack size follows from the kind of the row unless the sheet names the item. The sizes by kind are `ItemRowCompleter.StackSizeOf`, the editor's copy of the sheet: a size is changed in the sheet and there, and the build writes it into the assets.
- **The list and the table are held together by a test,** `ItemListTests`, which reads `_Item_List.md` and compares it with the catalog in both directions: name, kind, state, the material a name stands for with its conditions, and the marks.
- **A name** is the text of the key `item.<ID>`. `CoreInstaller` loads the generated names into `GameTexts` beside the written ones.
- **The catalog's hash** (`ItemCatalog.Hash`, a `StableHash`: FNV-1a over 32 bits) covers what a definition says of the item, its stack size included, in the catalog's order, and not how it looks. Which fields count is listed beside them, in `ItemDefinition.AddRulesTo`: a new field that changes a rule is added there. It is the same number in every process and on every platform. What it is for: [_Networking_Module › The Session](../Networking/_Networking_Module.md#the-session).
- **`MaterialSettings` has no defaults in code:** the asset `Settings_Materials` is the one copy of the sheet, and a test compares the two. Another test compares the stack size of every definition with the sheet.

---

## White-Block Shapes

Until the art returns a unit is shown as white primitives ([Rebuild_Plan](../../Development_Phases/Rebuild_Plan.md#rules-for-the-work)).

- **`WhiteBlockItemPresenter.CreateVisual(unit, parent, loose)`** builds the look of a unit under a parent, without colliders. It only decides which look applies: the blocks of every look are a table, `WhiteBlockLooks`, and `WhiteBlockSettings.AddBlock` turns one `WhiteBlock` into an object.
- **One look per container,** asked from `MaterialRules.ContainerOf`.
- **One look per `ItemLook`** for what has no container: the look is a field of the definition.
- **A lump is a chunk, a frozen liquid a block, a material that drifts a puff.**
- **Everything is white.** The meshes and the one material come from the asset `Settings_WhiteBlockShapes`. A condition does not show, and neither does a clock that is about to run out.

---

## Networking

- A unit and a stack replicate as their values, wherever they are. Nothing in this topic sends anything by itself.
- The tick in `ClockEndsAt` is the host's. Every peer counts down from it, so a clock needs no messages while it runs.
- A unit names its item by ID, which is why the join check compares the catalogs ([Network_Architecture §7](../Architectures/Network_Architecture.md#7-session-lifecycle)).

---

## The Item Table

A table of white blocks stands in the `Workshop` scene under `Test_Items`, so that items can be seen before an inventory holds them ([Rebuild_Plan › Step 4](../../Development_Phases/Rebuild_Plan.md#step-4-what-was-left-out)). Its code is in `Armotheca.DevTools`, which a release build does not have: before one is made, `Test_Items` leaves the scene as the test targets do ([_Interaction_Module › Test Targets](../Interaction/_Interaction_Module.md#test-targets)). It goes when the scene inventory can hold the same units.

- **One unit of every item of the catalog** lies on two long tables behind the spawn points, in the catalog's order, as `NewUnit` makes it. Nothing runs on these, so every peer lays them out from its own catalog, which the join check holds equal.
- **The live units** stand along the edge of the floor, one for each way a clock ends and one whose clock never runs. The host starts each clock, settles the unit when the tick is reached, shows what is left for a few seconds and then puts a fresh unit there; a lump is softened instead. The table sets the Blasting Powder off itself, since nothing else does yet.
- **Three live stacks** stand beside them. One grows: the host puts a fresh unit on it every few seconds with `StackRules.Join`, until it is full or its clock ends. The two others are laid full: one sets, one is gone.
- **Only the live places are replicated,** as one `SyncList<ItemStack>` on `TestItemTable`, the one object of the table in the scene; a live unit is a stack of one. The look of a place is that of one unit, rebuilt only when the unit is another one; the number of units is on the card.
- **Looking at a place tells what lies there.** A place is a target whose name is the unit's ([_Interaction_Module › Targeting](../Interaction/_Interaction_Module.md#targeting)), and a card of the test interface shows its kind, the number of units and the stack size, state, shape, container, conditions, whether it is a lump, and what its clock does next and in how many seconds.
- **A place offers a local `Read`** that opens nothing, because a target has to offer something to be one. It goes when a unit can be taken.

| File | What it holds |
| --- | --- |
| `DevTools/Items/TestItemTable.cs` | The networked component: the places and the stacks of the live ones |
| `DevTools/Items/TestLiveStacks.cs` | The host's part: it lays the live stacks, runs their clocks and starts a place anew |
| `DevTools/Items/TestLiveItem.cs`, `TestLiveKind.cs` | Which items are live, and what each of them shows |
| `DevTools/Items/TestItemPlace.cs` | One place: its block, the look of its unit, the target a player looks at, and the line the bot writes for it |
| `DevTools/Items/TestTableLayout.cs` | Where each place stands |
| `DevTools/Items/TestItemReport.cs` | The words of the card |
| `DevTools/Items/TestItemCard.cs` | The card of `PF_UI_TestItem_Card`, which `PlainUiBuilder` writes and nests in `PF_UI_Game_Test` |

---

## Unity C# Reference Code

The contracts of items that other modules read, as they are built: the values of a unit and of a stack, and the enums they and the rules speak in.

```csharp
// Core/Domain/ItemValue.cs
using System;
using PurrNet.Packing;

namespace Armotheca.Core
{
    /// <summary>
    /// One unit of an item as data. It is the same value wherever it is. Immutable: a change makes a new value. Conditions, a lump
    /// and a clock are for materials only: on a unit of anything else they are never set, whatever is called.
    /// </summary>
    public readonly struct ItemValue : IEquatable<ItemValue>, IPackedAuto
    {
        public bool IsNone => Category == ItemCategory.None;
        public bool IsMaterial => Category == ItemCategory.Material;
        public bool IsClockRunning => ClockEndsAt != 0;

        public static ItemValue None => default;

        public readonly string ItemId; // of a material that is a name for another one with a condition: that other one
        public readonly ItemCategory Category;
        public readonly MaterialConditions Conditions;
        public readonly bool IsLump; // a paste or a molten metal that has set
        public readonly uint ClockEndsAt; // host tick; 0 while no clock runs

        private ItemValue(string itemId, ItemCategory category, MaterialConditions conditions, bool isLump, uint clockEndsAt)
        {
            ItemId = itemId;
            Category = category;
            Conditions = conditions;
            IsLump = isLump;
            ClockEndsAt = clockEndsAt;
        }

        /// <summary>A unit of any category.</summary>
        public static ItemValue Of(string itemId, ItemCategory category)
        {
            return category == ItemCategory.None ? None : new ItemValue(itemId, category, MaterialConditions.None, false, 0);
        }

        public static ItemValue Material(string itemId, MaterialConditions conditions = MaterialConditions.None)
        {
            return new ItemValue(itemId, ItemCategory.Material, conditions, false, 0);
        }

        // ---------- Asking ----------

        public bool Has(MaterialConditions conditions)
        {
            return (Conditions & conditions) == conditions;
        }

        /// <summary>Whether the two can lie in one stack: equal in everything but the clock.</summary>
        public bool StacksWith(in ItemValue other)
        {
            return ItemId == other.ItemId && Category == other.Category && Conditions == other.Conditions && IsLump == other.IsLump;
        }

        // ---------- Changing ----------

        /// <summary>With exactly these conditions.</summary>
        public ItemValue With(MaterialConditions conditions)
        {
            return IsMaterial ? new ItemValue(ItemId, Category, conditions, IsLump, ClockEndsAt) : this;
        }

        public ItemValue WithLump(bool isLump)
        {
            return IsMaterial ? new ItemValue(ItemId, Category, Conditions, isLump, ClockEndsAt) : this;
        }

        public ItemValue WithClock(uint endsAt)
        {
            return IsMaterial ? new ItemValue(ItemId, Category, Conditions, IsLump, endsAt) : this;
        }

        // ---------- Equality ----------

        public bool Equals(ItemValue other)
        {
            return StacksWith(other) && ClockEndsAt == other.ClockEndsAt;
        }

        public override bool Equals(object obj)
        {
            return obj is ItemValue other && Equals(other);
        }

        public override int GetHashCode()
        {
            return HashCode.Combine(ItemId, (int)Category, (int)Conditions, IsLump, ClockEndsAt); // an enum would be boxed
        }
    }
}
```

```csharp
// Core/Domain/ItemStack.cs
using System;
using PurrNet.Packing;

namespace Armotheca.Core
{
    /// <summary>
    /// A number of equal units that lie together, as data: what one slot holds. The one clock of the stack is that of its unit.
    /// Immutable: a change makes a new value. How many units of an item fit is not known here: StackRules (Inventory) joins and parts stacks.
    /// ItemStackPacker writes it for the network.
    /// </summary>
    public readonly struct ItemStack : IEquatable<ItemStack>, IPackedAuto
    {
        public bool IsNone => Count == 0;

        public static ItemStack None => default;

        public readonly ItemValue Unit; // every unit of the stack is this one
        public readonly int Count;

        private ItemStack(in ItemValue unit, int count)
        {
            Unit = unit;
            Count = count;
        }

        /// <summary>So many of this unit. None for no unit, and for a count of zero or less.</summary>
        public static ItemStack Of(in ItemValue unit, int count = 1)
        {
            return unit.IsNone || count <= 0 ? None : new ItemStack(unit, count);
        }

        /// <summary>As many as before, and all of them this unit now.</summary>
        public ItemStack WithUnit(in ItemValue unit)
        {
            return Of(unit, Count);
        }

        public ItemStack WithCount(int count)
        {
            return Of(Unit, count);
        }

        // ---------- Equality ----------

        public bool Equals(ItemStack other)
        {
            return Unit.Equals(other.Unit) && Count == other.Count;
        }

        public override bool Equals(object obj)
        {
            return obj is ItemStack other && Equals(other);
        }

        public override int GetHashCode()
        {
            return HashCode.Combine(Unit, Count);
        }
    }
}
```

```csharp
// Core/Domain/ItemCategory.cs
namespace Armotheca.Core
{
    /// <summary>The kinds of items. Replicated and saved: a number in use never changes.</summary>
    public enum ItemCategory : byte
    {
        None = 0,
        Material = 1,
        Component = 2,
        Weapon = 3,
        Helper = 4,
        Letter = 5,
        Catalyst = 6
    }
}
```

```csharp
// Core/Domain/MaterialState.cs
namespace Armotheca.Core
{
    /// <summary>What a material is: decides how it is moved and what it is kept in. Stored in the item assets: a number in use never changes.</summary>
    public enum MaterialState : byte
    {
        Solid = 0,
        Flame = 1,
        Paste = 2,
        Molten = 3,
        Powder = 4,
        Liquid = 5,
        Essence = 6,
        Vapour = 7
    }
}
```

```csharp
// Core/Domain/MaterialConditions.cs
using System;

namespace Armotheca.Core
{
    /// <summary>What a material has on top of its state. Replicated and saved: a number in use never changes.</summary>
    [Flags]
    public enum MaterialConditions : byte
    {
        None = 0,
        Hot = 1 << 0,
        Cold = 1 << 1,
        Charged = 1 << 2,
        Sealed = 1 << 3
    }
}
```

```csharp
// Inventory/Domain/MaterialShape.cs
namespace Armotheca.Inventory
{
    /// <summary>How a unit is moved: one at a time, or as a flow. None: nothing moves it, as a flame that stays where it burns and smoke that drifts.</summary>
    public enum MaterialShape : byte
    {
        None = 0,
        Shaped = 1,
        Shapeless = 2
    }
}
```

```csharp
// Inventory/Domain/MaterialContainer.cs
namespace Armotheca.Inventory
{
    /// <summary>What a unit of a material is kept or carried in. Never stored in the unit: it follows from its state and from where it is.</summary>
    public enum MaterialContainer : byte
    {
        None = 0,
        Pot = 1,
        Sack = 2,
        Jar = 3,
        Ladle = 4,
        Phial = 5,
        EmberPot = 6
    }
}
```

```csharp
// Inventory/Domain/ClockKind.cs
namespace Armotheca.Inventory
{
    /// <summary>The clocks of a unit, by what happens when one ends. A unit has at most one of them by itself, and never the last.</summary>
    public enum ClockKind : byte
    {
        None = 0,
        Fading = 1, // a condition goes
        Setting = 2, // a paste or a melt becomes a lump
        Thinning = 3, // bound smoke is gone
        Dying = 4, // an ember is out
        Bursting = 5 // it goes off; something else has to start this one
    }
}
```

```csharp
// Inventory/Domain/ClockOutcome.cs
namespace Armotheca.Inventory
{
    /// <summary>What became of a unit whose clock ran out. After Gone and Burst nothing is left of it.</summary>
    public enum ClockOutcome : byte
    {
        Changed = 0,
        Gone = 1,
        Burst = 2
    }
}
```

The other files of items:

| File | What it holds |
| --- | --- |
| `Core/Data/ItemDefinition.cs` | What every unit of one item shares, or a name for a material with a condition; makes a fresh unit |
| `Core/Data/ItemCatalog.cs` | Every definition: the lookup by ID, the name a unit goes by, and the hash |
| `Core/Domain/StableHash.cs` | A number for some content that is the same in every process and on every platform |
| `Core/Data/ItemLook.cs` | The white-block looks a definition chooses from |
| `Inventory/Domain/MaterialRules.cs` | What a material is and what is done to it: state, shape, container and conditions |
| `Inventory/Domain/ClockRules.cs` | The one clock of a unit: which it has, starting and stopping it, and what is left when it ends |
| `Inventory/Domain/UnitMaterial.cs` | The material of a unit and what it is right now, found with one look into the catalog; both rule classes read it |
| `Inventory/Domain/StackRules.cs` | Every rule of a stack: its size, joining with the shared clock, taking units out, settling |
| `Core/Domain/ItemStackPacker.cs` | How a stack is written to the network and read from it |
| `Inventory/Data/MaterialSettings.cs` | The lengths of the clocks |
| `Inventory/Data/WhiteBlockSettings.cs` | The type of the asset `Settings_WhiteBlockShapes`: the three meshes and the one material of the white blocks, and the adding of one block |
| `Inventory/Data/WhiteBlock.cs` | One block of a look: its shape, place, size and turn |
| `Inventory/View/WhiteBlockLooks.cs` | The blocks every look is made of, as a table |
| `Inventory/View/WhiteBlockItemPresenter.cs` | Decides which look a unit has and builds it |
| `Editor/Items/ItemTable.cs` | The one table of every item, in the order of the list: data only |
| `Editor/Items/ItemRow.cs` | A row of the table, and the short ways to write one |
| `Editor/Items/ItemRowCompleter.cs` | Fills in what a row leaves out: the stack size by kind, and what a name takes from its plain material |
| `Editor/Items/ItemBuilder.cs` | Writes the definitions, the catalog and the names from the table |
| `Editor/Items/IsExternalInit.cs` | What the compiler needs for the records of the table |

---

## Testing Notes

- **EditMode (`MaterialStateTests`):** shape and container of every state, kept and loose; a lump and a frozen liquid are solids without a container, and only a liquid freezes; a material that drifts; the clock of every state and that a condition takes it over; a running clock is the unit's own unless the unit bursts; one condition fades at a time and none under a seal; what is no material has no state, shape, container, condition, lump or clock, whatever is called on it; a fresh unit of every category.
- **EditMode (`MaterialTests`):** Hot against Cold, the other conditions together, a seal that stays; what a recipe matches; a clock starts at its full length and one that runs goes on; the lengths are those of the balancing sheet, read from the doc; a clock that is not the unit's own; only what bursts can be set off; every outcome of `Settle`, two fading conditions one after the other, a frozen liquid that thaws; `Soften`.
- **EditMode (`ItemStackTests`):** there is no stack of no unit or of no units; which units are equal, and that the clock does not count; two stacks are equal when the unit with its clock and the count are, and comparing them makes no garbage; an empty, a single and a large stack come back from PurrNet's packer as they went in.
- **EditMode (`StackRulesTests`):** the size of every kind; joining with equal and unequal numbers of units on each side, the rounding, ticks near the end of the range, one side or neither with a clock that runs, units that do not fit and keep their own clock, joining onto nothing, units that are not equal; taking some, all, more than there are and none; settling for every outcome with the count kept; no rule gives a stack over its size or loses a unit; the stack sizes are those of the balancing sheet.
- **EditMode (`ItemTests`):** two units are equal when everything about them is, and comparing them makes no garbage; the name a unit goes by; the hash is fixed, equal for equal content and different for any other definition or one more item; every item has an ID of its own, a category and a name; every name for a material with a condition stands for a plain material.
- **EditMode (`ItemListTests`):** the list of the design and the catalog say the same, in both directions ([Data](#data)). It and the test of the sheet are skipped where the docs do not lie beside the game; `DocsTables` reads the tables of a doc for both.
- **EditMode (`WhiteBlockTests`):** every item is built of white blocks without colliders; every container, a lump, a frozen liquid, a material that drifts and every look are their own; a vessel is seen only while the unit is loose.
- **PlayMode (`ItemTableTests`):** the table shows every item of the catalog; a player can stand in front of every place, targets it and reads its card, and the press opens nothing; a live unit becomes what the rules say when its clock ends, and a fresh one follows; a unit that joins the growing stack moves the stack's clock to what `StackRules.Join` gives.
- **PlayMode, second process (`TwoPlayerTests`):** a guest that plays the bot's scenario `items` writes the same line as the host for every live place, and again after one changed: a condition, a running clock, a lump, an empty place, and the count and the clock of a stack after a join arrive. The denial for other items: [_Networking_Module › Testing Notes](../Networking/_Networking_Module.md#testing-notes).

---

## Waits for Later Steps

What `master` holds of items and this branch does not ([Rebuild_Plan](../../Development_Phases/Rebuild_Plan.md#the-order)).

- **Parts, stocks and modifiers:** `ItemPart`, `ModifierMark` and the stock of a Turned Shaft. A component or a weapon is a unit with its category and its ID until Crafting says what it is made of.
- **The tier of a helper,** and whether its unit carries more than that: with Processing.
- **What a letter's unit says:** with Orders.
- **Comparing units for a filter,** which keeps to an item whatever its conditions (`IsSameItem` on `master`): with Inventory, which asks.
- **What sets a unit off and for how long:** with Processing (a lit fire beside the unit) and Inventory (spilling it).
- **Slots:** `ItemStack` is what a slot will hold; which stacks an inventory takes, and merging two stacks that lie in one, return with the inventories.
- **A pile of powder, and what a thawed block leaves on the floor:** with the scene inventory.
- **The tier, the colour and the icon of an item:** with Research, and with the art.

---

## Open Technical Questions

- **Two fading conditions on one unit** end one at a time, in the order Hot, Cold, Charged, and the next waits for a new start. Whether that is the rule is a question of the design ([M_Item_Conditions › Open Questions](../../GDD/02_Systems/Inventory/M_Item_Conditions.md#open-questions)).
