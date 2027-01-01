---
id: Items
type: topic
module: Inventory
status: Draft
---

# Items

> **Module:** [_Inventory_Module](_Inventory_Module.md) · **Design:** [M_Item](../../GDD/02_Systems/Inventory/M_Item.md) · [M_Item_Conditions](../../GDD/02_Systems/Inventory/M_Item_Conditions.md) · [_Item_List](../../GDD/03_Entities/Items/_Item_List.md)

**Contents:** [Problem](#problem) · [Class Diagram](#class-diagram) · [Technical Specifications](#technical-specifications) · [Architecture](#architecture--implementation-approaches) · [Items and Units](#items-and-units) · [Stacks](#stacks) · [Material States](#material-states) · [Material Containers](#material-containers) · [Material Conditions](#material-conditions) · [Clocks](#clocks) · [Mishaps](#mishaps) · [Data](#data) · [White-Block Shapes](#white-block-shapes) · [Networking](#networking) · [Reference Code](#unity-c-reference-code) · [Testing Notes](#testing-notes) · [Waits for Later Steps](#waits-for-later-steps)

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

Simplified, in two parts: what a unit and an item are, and the rules that work on them. The white-block looks and the rows of the editor's table are not drawn.

- **Members:** each is shown with its type, and a method with what it returns; what a method gives back besides is an `out` parameter.
- **Arrows:** inherits (a base class), implements (an interface), contains (a field of that type), holds many (a list of them), creates (makes values or assets of that type) and uses (calls it or takes it as a parameter). `IEquatable`, which both values implement, is left out.

### Values and Definitions

```mermaid
classDiagram
    direction LR

    class ItemValue {
        <<struct, Core>>
        Item : ItemDefinition
        Conditions : MaterialConditions
        IsLump : bool
        ClockEndsAt : uint
        Make : ItemMake
        State : MaterialState?
        IsFrozen : bool
        Drifts : bool
        Bursts : bool
        Form : ItemDefinition
        NameKey : string
        Has(conditions) bool
        StacksWith(other) bool
    }
    class ItemMake {
        <<Core>>
        Part : ItemPart
        Payload : ItemPart?
    }
    class ItemPart {
        <<struct, Core>>
        Stock : ItemDefinition
        Quality : int
        FirstModifier : ModifierDefinition
        SecondModifier : ModifierDefinition
    }
    class ModifierDefinition {
        <<asset, Core>>
        ModifierId : string
        Group : ModifierGroup
        Material : ItemDefinition
    }
    class ItemStack {
        <<struct, Core>>
        Unit : ItemValue
        Count : int
        RoomFor(unit) int
        Join(from, out left) ItemStack
        Take(count, out left) ItemStack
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
        Plain : ItemDefinition
        Forms : IReadOnlyList~ItemDefinition~
        Conditions : MaterialConditions
        Look : ItemLook
        FlowColor : Color
        ComesInStocks : bool
        BaseDamage : int
        TreatmentLife : int
        HasMake : bool
        Helper : HelperKind
        HelperTier : int
        NameKey : string
        NewUnit(make) ItemValue
    }
    class ItemCatalog {
        <<asset, Core>>
        Items : IReadOnlyList~ItemDefinition~
        Modifiers : IReadOnlyList~ModifierDefinition~
        Hash : uint
        TryGet(itemId, out definition) bool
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

    ScriptableObject <|-- ItemDefinition : inherits
    ScriptableObject <|-- ItemCatalog : inherits
    ScriptableObject <|-- ModifierDefinition : inherits
    ScriptableObject <|-- MaterialSettings : inherits

    ItemStack *-- ItemValue : contains
    ItemValue *-- ItemDefinition : contains
    ItemValue *-- ItemMake : contains
    ItemMake *-- ItemPart : contains one or two
    ItemPart *-- ModifierDefinition : contains up to two
    ItemDefinition o-- ItemDefinition : holds many
    ItemCatalog o-- ItemDefinition : holds many
    ItemCatalog o-- ModifierDefinition : holds many

    ItemDefinition ..> ItemValue : creates
    ItemBuilder ..> ItemDefinition : creates
    ItemBuilder ..> ItemCatalog : creates
    ItemBuilder ..> ItemTable : uses
```

### Rules

The boxes without members are those of the first part.

```mermaid
classDiagram
    direction LR

    class MaterialRules {
        <<static, Inventory>>
        ShapeOf(unit) MaterialShape
        ContainerOf(unit) MaterialContainer
        Matches(unit, item, conditions) bool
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
        HasEnded(unit, tick) bool
        Settle(unit, out rest) ClockKind
        Settle(stack, out rest) ClockKind
    }
    class LooseRules {
        <<static, Inventory>>
    }
    class WhiteBlockItemPresenter {
        <<view, Inventory>>
        CreateLying(unit, place, loose) GameObject
    }
    class ItemValue {
        <<struct, Core>>
    }
    class ItemStack {
        <<struct, Core>>
    }
    class MaterialSettings {
        <<asset, Inventory>>
    }

    MaterialRules ..> ItemValue : uses
    MaterialRules ..> ClockRules : uses
    ClockRules ..> ItemValue : uses
    ClockRules ..> ItemStack : uses
    ClockRules ..> MaterialSettings : uses
    WhiteBlockItemPresenter ..> MaterialRules : uses
    WhiteBlockItemPresenter ..> LooseRules : uses
    WhiteBlockItemPresenter ..> ItemValue : uses
```

---

## Technical Specifications

- **A unit is a value.** It is compared and replicated everywhere, so it stays flat, small and immutable.
- **Rules are pure.** They take a unit and, where time matters, the settings and the host clock, and give a unit back. They hold no state and read no time of their own.
- **Enums that are stored or replicated** give every value an explicit number, and a number in use never changes ([Code Style §4](../../Guidelines/Code_Style.md#4-what-is-stored-or-sent)).
- **An ID is text and stays in the definition.** Code compares and hands on definitions; only the item table, tests and what is saved name an item by its ID.

---

## Architecture & Implementation Approaches

### Selected: Approach A — A unit is a value, an item is a definition

**Key statements**
- A unit is one `ItemValue`: its item, and for a material its conditions, whether it is a lump, and the tick at which its clock ends.
- An item is an `ItemDefinition` in `ItemCatalog`: what every unit of it shares, such as its material state.
- A stack is one `ItemStack`: a unit and a count. Every unit of a stack is that one value, so the stack's one clock is the clock of its unit, and a stack costs the wire one number more than a unit.
- A unit points at its `ItemDefinition`, so it answers for itself: its state, whether it bursts, what it is called. A stack answers how many units it takes, and joins and parts itself. Nobody needs the catalog to ask.
- `MaterialRules` is the one place that lays a condition, and `ClockRules` the one that starts or clears a clock and settles a unit whose clock has ended.
- The definitions and the catalog are in `Armotheca.Core`, because a module below Inventory needs them: Networking compares the catalog of two peers. `ItemValue` and `ItemStack` are there because they are what is replicated, and the `Domain` of a module stays free of PurrNet. The rules and what they answer in are in `Armotheca.Inventory`.

**Key decisions**
- A condition can be laid on many materials, so conditions are data on the unit and not part of an ID.
- The design allows one timed thing per material, so one field for the clock is enough, and which property it ends follows from the unit.
- State and material container follow from the rest of the unit, so storing them would only allow them to be wrong.
- Only a material has a state, conditions and a clock, so the value itself refuses them on every other unit: no caller can make a Hot helper.

### Rejected

- **Approach B — One item per named material:** heating, freezing and sealing would each need an item per material, and a sealed or thawing copy of every one of them.
- **Approach C — A list of conditions with a timer each:** variable length on the wire and in every comparison, for a case the design excludes.
- **Approach D — A class per kind of item:** a unit would no longer be a value, and every slot and every RPC would carry a reference.
- **Approach E — A count inside `ItemValue`:** every rule of a unit would have to say what it does to a number of them, and a unit could no longer be taken for one.
- **Approach F — A stack as a list of units with a clock each:** the design gives a stack one clock, and a list would make every slot of variable length on the wire.
- **Approach G — A lump as a fifth condition:** the design has four, and everything that lists or matches conditions would have to leave the fifth out.
- **Approach H — A unit that holds the ID of its item** (built until 2026-12-31): every question about a unit needed the catalog, so nearly every rule, filter, view and service was handed it, and the ID went over the network as text.

---

## Items and Units

- **`ItemValue`** is one unit, and `ItemValue.None` is no unit. What it holds, and that everything but the item stays empty on what is no material: [Reference Code](#unity-c-reference-code).
- **Each tier of a helper is an item of its own** (`Helper`, `HelperTier`), so a unit of one carries nothing that a unit of another item does not, and stacks, recipes and names need no rule for it.
- **A unit is made by its item.** `ItemDefinition.NewUnit()` gives a fresh unit without a clock.
- **What a unit was made from** is its `Make`, a reference that is null for everything that does not keep it. Components, weapons and Turned Shafts do ([_Crafting_Module › Parts](../Crafting/_Crafting_Module.md#parts)).
- **A material with a name for one of its conditions,** such as a Glowing Ingot ([M_Item_Conditions › Where Conditions Are Used](../../GDD/02_Systems/Inventory/M_Item_Conditions.md#where-conditions-are-used)), is a definition that points at its plain material (`Plain`) and names the conditions (`Conditions`). A unit of it points at the plain material and carries those conditions, so a Glowing Ingot whose heat is gone is an Iron Ingot without any step in between. `ItemValue.Form` is the definition a unit goes by: the one of `ItemDefinition.Forms` with the most conditions that the unit has, else the plain one. The name and the look follow it; the state, the marks and the stack size are read from the plain material.
- **A unit is whole and has no identity of its own.** Two units with equal values are the same thing, which is why a stack needs only one value and a count.

---

## Stacks

Design: [M_Item › Stacks](../../GDD/02_Systems/Inventory/M_Item.md#stacks) and [M_Item_Conditions › The Clock of a Stack](../../GDD/02_Systems/Inventory/M_Item_Conditions.md#the-clock-of-a-stack).

- **`ItemStack.None`** is an empty slot, and there is no stack of no unit or of no units ([Reference Code](#unity-c-reference-code)).
- **`ItemValue.StacksWith(other)`** is what the design calls equal units: everything of two values but the clock ([Clocks](#clocks)), what they were made from included, and for a unit that bursts also that both are set off or neither is ([M_Item_Conditions › A Burst](../../GDD/02_Systems/Inventory/M_Item_Conditions.md#a-burst)).
- **`stack.RoomFor(unit)`** is how many more units like it a stack takes: a whole stack where nothing lies yet, none where the units do not stack. The stack size is `ItemDefinition.StackSize`.
- **`stack.Join(from, out left)`** puts as many units of `from` on the stack as fit and gives the joined stack; `left` is what did not fit, as it was. Joining onto an empty stack is taking up to the stack size.
- **The joined clock** is worked out on the two `ClockEndsAt`, to the nearest tick. The average of two ends is the average of the time left, so the rule needs no "now".
- **Whoever joins makes the two clocks comparable first:** it settles a stack whose clock has ended, and starts or clears both clocks as the place they lie in asks. The rule averages the ends as they are; where only one of the two runs, the joined stack runs on that one. The inventories do it before every join ([_Inventory_Module › Clocks](_Inventory_Module.md#clocks)).
- **`stack.Take(count, out left)`** takes so many units out, or all there are.
- **`ClockRules.Settle(stack, out rest)`** settles every unit at once ([Mishaps](#mishaps)): the count stays, or nothing is left.
- **No rule makes a stack larger than its size or loses a unit.**
- **On the wire a stack is its count, and its unit only when the count is not 0** (`ItemStackPacker`), so an empty slot costs one byte. How a unit is written: [Networking](#networking). A `SyncList` sends its whole list again after a change ([Network_Architecture §4](../Architectures/Network_Architecture.md#4-replication-primitives)).

---

## Material States

- **`ItemValue.State`** is the state a unit is in now. It is the state of its item, apart from two cases the design names: a lump and a frozen liquid are solids (`IsFrozen`). What is no material has none.
- **`MaterialRules.ShapeOf(unit)`** says how a unit is moved, from the state. `MaterialShape.None` is for a flame, for a material that drifts, and for what is no material: whether a component flies as a wisp is decided by what sends it ([_Transport_Module](../Transport/_Transport_Module.md#sending)).
- **A material that drifts** ([M_Item › Shaped](../../GDD/02_Systems/Inventory/M_Item.md#shaped)) is the mark `Drifts` of the item.

---

## Material Containers

- **`MaterialRules.ContainerOf(unit)`** gives the container of its own or the vessel a unit is carried in. It follows from the unit alone and does not ask where the unit is.
- **A view asks for the container when it shows a unit,** and no code creates, moves or removes one.

---

## Material Conditions

- **`MaterialRules.Lay(unit, conditions)`** lays conditions on a unit, and asserts that the unit then has at most one that fades ([M_Item_Conditions › One Fading Condition](../../GDD/02_Systems/Inventory/M_Item_Conditions.md#one-fading-condition)). Whoever lays one makes sure of that, as a recipe does by the conditions it names. It stops the clock, because a condition is laid where the unit does not yet run.
- **`MaterialRules.Matches(unit, item, conditions)`** is what a recipe asks ([M_Material_Processing › Recipes](../../GDD/02_Systems/Processing/M_Material_Processing.md#recipes)). `Matches(unit, item)` takes the conditions from the item: a name such as Glowing Ingot asks for its plain material that is Hot, and a plain material for no condition. A lump matches nothing until it is soft again.
- **A condition that fades** is taken off by `Settle` when the clock ends ([Mishaps](#mishaps)); nothing else takes one off, and nothing takes `Sealed` off.

---

## Clocks

- **One clock:** `ItemValue.ClockEndsAt` is an absolute host tick, and 0 means that no clock runs.
- **Which clock a unit has by itself** follows from the unit: a fading condition if it has one (`FadingOf`), else the clock of its state. `ClockRules.KindOf(unit)` gives it as a `ClockKind`.
- **No clock** in a Sealed unit, in a material that drifts and in what is no material. A lump no longer sets, so the only clock it can have is that of a condition that fades.
- **`ClockRules.Start(unit, settings, clock)`** gives a unit its clock at full length, from `MaterialSettings`. A clock that already runs goes on. A unit without a clock of its own comes back with none, so a clock that something else gave it is cleared.
- **`ClockRules.Clear(unit)`** stops it.
- **`ClockRules.RunningKindOf(unit)`** says what the clock that runs will do: `None` while none runs, `Bursting` for a unit that bursts, else the unit's own clock. A view that shows what is about to happen asks this one.
- **`ClockRules.Settle(unit, out rest)`** says what is left when a clock has ended ([Mishaps](#mishaps)).
- **`ClockRules.HasEnded(unit, tick)`** says that a running clock has reached its tick.
- **Who calls them:** a clock is started when a stack arrives somewhere, held up by the inventory it lies in and ended by the clock service ([_Inventory_Module › Clocks](_Inventory_Module.md#clocks)).

---

## Mishaps

What `Settle` answers, as the `ClockKind` that ended and the unit that remains:

| What ended | `ClockKind` | What `Settle` gives back |
| --- | --- | --- |
| A fading condition | `Fading` | The unit without that condition. A frozen liquid is a liquid again, and the place it lies in decides whether that stays ([_Inventory_Module › Clocks](_Inventory_Module.md#clocks)) |
| A paste or a molten metal set | `Setting` | The unit as a lump: a solid |
| Bound smoke thinned out, an ember died | `Thinning`, `Dying` | No unit |
| A unit that bursts, with a clock running | `Bursting` | No unit |
| A clock that was not the unit's own, on a unit that does not burst | `None` | The unit as it is, without the clock |

- **A lump is put right by its maker:** `MaterialRules.Soften(unit)` makes it the paste or the molten metal it was, and touches nothing else of the unit.
- **A unit that bursts** is the mark `Bursts` of the item. It has no clock of its own. `ClockRules.SetOff(unit, endsAt)` gives it the short one, and does nothing to any other unit. The fire of a neighbour does so ([_Building_Module › Neighbours](../Building/_Building_Module.md#neighbours)). It goes off at once when it is dropped ([_Inventory_Module › Clocks](_Inventory_Module.md#clocks)).

---

## Data

| Definition (SO) | Field | Supplied by |
| --- | --- | --- |
| `ItemDefinition` | `ItemId`, `Category`, `State`, `IsRaw`, `Bursts`, `Drifts`, `Plain` and `Conditions` of a material named for a condition | [_Item_List](../../GDD/03_Entities/Items/_Item_List.md) |
| `ItemDefinition` | `StackSize` | [Inventory › Stack Sizes](../../GDD/06_Balancing/Inventory.md#stack-sizes) |
| `ItemDefinition` | `ComesInStocks`, `BaseDamage`, `TreatmentLife` | [_Crafting_Module › Data](../Crafting/_Crafting_Module.md#data) |
| `ItemDefinition` | `Helper`, `HelperTier` | [_Item_List › Helpers](../../GDD/03_Entities/Items/_Item_List.md#helpers) |
| `ItemDefinition` | `Look`, `FlowColor` | Technical: the white block a unit is shown as ([White-Block Shapes](#white-block-shapes)), and the colour of a stream of what is Shapeless ([_Transport_Module › The View](../Transport/_Transport_Module.md#the-view)) |
| `ItemCatalog` | The definitions, in the order of the list | The editor script |
| `MaterialSettings` | The length of each clock | [Inventory › Clocks](../../GDD/06_Balancing/Inventory.md#clocks) |

- **The definitions are written by an editor script,** **Armotheca › Build › Items** (`ItemBuilder`), from one table in code, `ItemTable`: a row per item, in the order of the list. It writes an asset `Item_<ID>` for every row, the catalog `Catalog_Items`, and the names as `Texts_Items.txt`, and it deletes the asset of a row that is gone. An item is added or changed in the table, never in an asset.
- **A row says only what does not follow:** the ID is the name of the list in one word (`IronIngot`, `StarSteel`), a name for a material with a condition takes state, look and stack size from its plain row, what is no solid needs no look of its own, and the stack size follows from the kind of the row unless the sheet names the item. The sizes by kind are in `ItemRow`, the editor's copy of the sheet: a size is changed in the sheet and there, and the build writes it into the assets.
- **The list and the table are held together by a test,** `ItemListTests`, which reads `_Item_List.md` and compares it with the catalog in both directions: name, kind, state, the material a name stands for with its conditions, and the marks.
- **A name** is the text of the key `item.<ID>`. `CoreInstaller` loads the generated names into `GameTexts` beside the written ones.
- **The catalog's hash** (`ItemCatalog.Hash`, a `StableHash`: FNV-1a over 32 bits) covers what a definition says of the item, its stack size included, in the catalog's order, and not how it looks. Which fields count is listed beside them, in `ItemDefinition.AddRulesTo`: a new field that changes a rule is added there. It is the same number in every process and on every platform. What it is for: [_Networking_Module › The Session](../Networking/_Networking_Module.md#the-session).
- **`MaterialSettings` has no defaults in code:** the asset `Settings_Materials` is the one copy of the sheet, and a test compares the two. Another test compares the stack size of every definition with the sheet.

---

## White-Block Shapes

Until the art returns a unit is shown as white primitives ([Rebuild_Plan](../../Development_Phases/Rebuild_Plan.md#rules-for-the-work)).

- **`WhiteBlockItemPresenter.CreateLying(unit, place, loose)`** builds the look of a unit under a place, without colliders, and lays it down there: its middle above the place and its lowest point on it. It only decides which look applies: the blocks of every look are a table, `WhiteBlockLooks`, and `WhiteBlockSettings.AddBlock` turns one `WhiteBlock` into an object.
- **One look per container and per vessel,** asked from `MaterialRules.ContainerOf`. A unit is shown in its vessel wherever it is, also in a storage, where it stands open by the design: a white block has no look for a liquid by itself.
- **One look per `ItemLook`** for what has no container: the look is a field of the definition.
- **A lump is a chunk, a frozen liquid a block, a material that drifts a puff, and a powder that lies loose a pile** ([_Inventory_Module › The Scene Inventory](_Inventory_Module.md#the-scene-inventory)).
- **Everything is white.** The meshes and the one material come from the asset `Settings_WhiteBlockShapes`. A condition does not show, and neither does a clock that is about to run out.

---

## Networking

- A unit and a stack replicate as their values, wherever they are. Nothing in this topic sends anything by itself.
- The tick in `ClockEndsAt` is the host's. Every peer counts down from it, so a clock needs no messages while it runs.
- **What a unit was made from** follows it where its item keeps that ([_Crafting_Module › Networking](../Crafting/_Crafting_Module.md#networking)).
- **An item crosses the network as its place in the catalog,** a small number (`ItemStackPacker`). It means the same item on both sides because a joiner whose catalog has another hash is refused ([Network_Architecture §7](../Architectures/Network_Architecture.md#7-session-lifecycle)). PurrNet's packers are static and get no services, so the packer holds the one static link to the catalog, which `CoreInstaller` sets.
- **An item and a modifier can also be sent by themselves,** or none of either: a letter does that ([_Orders_Module › Networking](../Orders/_Orders_Module.md#networking)).
- **What is saved keeps the ID as text:** the place of an item changes when the list does.

---

## Unity C# Reference Code

The contracts of items that other modules read, as they are built: the values of a unit and of a stack, and the enums they and the rules speak in.

```csharp
// Core/Domain/ItemValue.cs
using System;
using System.Runtime.CompilerServices;

namespace Armotheca.Core
{
    /// <summary>
    /// One unit of an item as data, which knows what it is: it points at its item. It is the same value wherever it is. Immutable: a
    /// change makes a new value. Conditions, a lump and a clock are for materials only: on a unit of anything else they are never set,
    /// whatever is called. A fresh one comes from ItemDefinition.NewUnit, which also sees to it that it has a make exactly where its item
    /// keeps one; ItemStackPacker writes it for the network.
    /// </summary>
    public readonly struct ItemValue : IEquatable<ItemValue>
    {
        public bool IsNone => Item is null;
        public ItemCategory Category => IsNone ? ItemCategory.None : Item.Category;
        public bool IsMaterial => Category == ItemCategory.Material;
        public bool IsClockRunning => ClockEndsAt != 0;

        /// <summary>Which helper it is. None for anything else, and for no unit.</summary>
        public HelperKind Helper => IsNone ? HelperKind.None : Item.Helper;

        /// <summary>The state it is in now: a lump and a frozen liquid are solids. Null for what is no material.</summary>
        public MaterialState? State => !IsMaterial ? null : IsLump || IsFrozen ? MaterialState.Solid : Item.State;

        /// <summary>A liquid that is Cold: a solid block, until it thaws.</summary>
        public bool IsFrozen => IsMaterial && Item.State == MaterialState.Liquid && Has(MaterialConditions.Cold);

        /// <summary>Loose smoke: nothing holds it or moves it, and it has no clock.</summary>
        public bool Drifts => IsMaterial && Item.Drifts;

        /// <summary>It goes off when it is dropped, and when a clock that something else started ends.</summary>
        public bool Bursts => IsMaterial && Item.Bursts;

        /// <summary>What it goes by: the name with the most conditions it has, else its item. Null for no unit.</summary>
        public ItemDefinition Form
        {
            get
            {
                if (Conditions != MaterialConditions.None)
                {
                    foreach (var form in Item.Forms)
                    {
                        if (Has(form.Conditions))
                        {
                            return form;
                        }
                    }
                }

                return Item;
            }
        }

        /// <summary>The text key of what it goes by. Null for no unit.</summary>
        public string NameKey => IsNone ? null : Form.NameKey;

        public static ItemValue None => default;

        public readonly ItemDefinition Item; // the plain one, never a name for it with a condition
        public readonly MaterialConditions Conditions;
        public readonly bool IsLump; // a paste or a molten metal that has set
        public readonly uint ClockEndsAt; // host tick; 0 while no clock runs
        public readonly ItemMake Make; // what it was made from; null for everything that does not keep it

        internal ItemValue(ItemDefinition item, MaterialConditions conditions, bool isLump = false, uint clockEndsAt = 0, ItemMake make = null)
        {
            Item = item;
            Conditions = conditions;
            IsLump = isLump;
            ClockEndsAt = clockEndsAt;
            Make = make;
        }

        // ---------- Asking ----------

        public bool Has(MaterialConditions conditions)
        {
            return (Conditions & conditions) == conditions;
        }

        /// <summary>
        /// Whether the two are equal units, which can lie in one stack. The clock counts only for what bursts: a unit that is set off is
        /// not equal to one that is not.
        /// </summary>
        public bool StacksWith(in ItemValue other)
        {
            return ReferenceEquals(Item, other.Item) && Conditions == other.Conditions && IsLump == other.IsLump &&
                   Equals(Make, other.Make) && (IsClockRunning == other.IsClockRunning || !Bursts);
        }

        // ---------- Changing ----------

        /// <summary>With exactly these conditions.</summary>
        public ItemValue With(MaterialConditions conditions)
        {
            return IsMaterial ? new ItemValue(Item, conditions, IsLump, ClockEndsAt, Make) : this;
        }

        public ItemValue WithLump(bool isLump)
        {
            return IsMaterial ? new ItemValue(Item, Conditions, isLump, ClockEndsAt, Make) : this;
        }

        public ItemValue WithClock(uint endsAt)
        {
            return IsMaterial ? new ItemValue(Item, Conditions, IsLump, endsAt, Make) : this;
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
            return HashCode.Combine(RuntimeHelpers.GetHashCode(Item), (int)Conditions, IsLump, ClockEndsAt, Make); // an enum would be boxed
        }
    }
}
```

```csharp
// Core/Domain/ItemMake.cs
using System;

namespace Armotheca.Core
{
    /// <summary>
    /// What a unit was made from. It never changes, so any number of units can point at one. The same weapon is another object on each
    /// peer: two makes are compared by what they say.
    /// </summary>
    public sealed class ItemMake : IEquatable<ItemMake>
    {
        /// <summary>The one part of a component or a material, and the foundation of a weapon.</summary>
        public ItemPart Part { get; }

        /// <summary>Of a weapon only.</summary>
        public ItemPart? Payload { get; }

        private ItemMake(in ItemPart part, in ItemPart? payload)
        {
            Part = part;
            Payload = payload;
        }

        /// <summary>For a component, and for a material that comes in stocks.</summary>
        public static ItemMake Of(in ItemPart part)
        {
            return new ItemMake(part, null);
        }

        /// <summary>For a weapon.</summary>
        public static ItemMake Of(in ItemPart foundation, in ItemPart payload)
        {
            return new ItemMake(foundation, payload);
        }

        public bool Equals(ItemMake other)
        {
            return ReferenceEquals(this, other) || (other != null && Part.Equals(other.Part) && Nullable.Equals(Payload, other.Payload));
        }

        public override bool Equals(object obj)
        {
            return Equals(obj as ItemMake);
        }

        public override int GetHashCode()
        {
            return HashCode.Combine(Part, Payload.GetValueOrDefault()); // a nullable one would be boxed
        }
    }
}
```

```csharp
// Core/Domain/ItemPart.cs
using System;
using System.Runtime.CompilerServices;

namespace Armotheca.Core
{
    /// <summary>
    /// What a component was made from: its stock, its Quality and up to two modifiers. A material that comes in stocks has the stock and
    /// nothing else. A weapon keeps the parts of both its components.
    /// </summary>
    public readonly struct ItemPart : IEquatable<ItemPart>
    {
        public readonly ItemDefinition Stock; // a plain material
        public readonly int Quality; // 0 for what has none
        public readonly ModifierDefinition FirstModifier; // null for none
        public readonly ModifierDefinition SecondModifier;

        public ItemPart(ItemDefinition stock, int quality = 0, ModifierDefinition firstModifier = null, ModifierDefinition secondModifier = null)
        {
            Stock = stock;
            Quality = quality;
            FirstModifier = firstModifier;
            SecondModifier = secondModifier;
        }

        public ItemPart WithQuality(int quality)
        {
            return new ItemPart(Stock, quality, FirstModifier, SecondModifier);
        }

        /// <summary>In the order of their groups, and one alone is the first: two parts are equal only if both stand in the same place.</summary>
        public ItemPart WithModifiers(ModifierDefinition firstModifier, ModifierDefinition secondModifier = null)
        {
            return new ItemPart(Stock, Quality, firstModifier, secondModifier);
        }

        public bool Equals(ItemPart other)
        {
            return ReferenceEquals(Stock, other.Stock) && Quality == other.Quality && ReferenceEquals(FirstModifier, other.FirstModifier) &&
                   ReferenceEquals(SecondModifier, other.SecondModifier);
        }

        public override bool Equals(object obj)
        {
            return obj is ItemPart other && Equals(other);
        }

        public override int GetHashCode()
        {
            return HashCode.Combine(RuntimeHelpers.GetHashCode(Stock), Quality, RuntimeHelpers.GetHashCode(FirstModifier), RuntimeHelpers.GetHashCode(SecondModifier));
        }
    }
}
```

```csharp
// Core/Domain/ItemStack.cs
using System;

namespace Armotheca.Core
{
    /// <summary>
    /// A number of equal units that lie together, as data: what one slot holds. The one clock of the stack is that of its unit.
    /// Immutable: a change makes a new value. Joining and taking never let a stack grow past the stack size of its item, and lose no
    /// unit. ItemStackPacker writes it for the network.
    /// </summary>
    public readonly struct ItemStack : IEquatable<ItemStack>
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

        // ---------- Joining ----------

        /// <summary>How many more units like this one it takes. A whole stack of them where nothing lies yet; 0 for a unit that is not equal to those in it.</summary>
        public int RoomFor(in ItemValue unit)
        {
            var canJoin = !unit.IsNone && (IsNone || Unit.StacksWith(unit));
            return canJoin ? Math.Max(0, unit.Item.StackSize - Count) : 0;
        }

        /// <summary>
        /// Puts as many units of the other stack on this one as fit, and gives the joined stack. The time left is shared by the units that
        /// lie together then. What does not fit is left with the clock it had: everything, if the units are not equal.
        /// The two ends are averaged as they are: the caller first settles a stack whose clock has ended, and starts or clears both
        /// clocks as the place they lie in asks. Where only one of the two clocks runs, the joined stack runs on that one.
        /// </summary>
        public ItemStack Join(ItemStack from, out ItemStack left)
        {
            var joining = from.WithCount(Math.Min(from.Count, RoomFor(from.Unit)));
            var joined = joining.IsNone ? this : Of(joining.Unit.WithClock(SharedClock(joining)), Count + joining.Count);
            left = from.WithCount(from.Count - joining.Count); // last: it may go into the variable of this stack
            return joined;
        }

        /// <summary>
        /// The average of both ends, weighted by the units on each side, to the nearest tick. The average of the ends is the average of
        /// the time left, whatever the time is now.
        /// </summary>
        private uint SharedClock(in ItemStack joining)
        {
            var endsAt = Unit.ClockEndsAt;
            var joiningEndsAt = joining.Unit.ClockEndsAt;
            if (endsAt == 0 || joiningEndsAt == 0)
            {
                return Math.Max(endsAt, joiningEndsAt); // the one that runs, if any. An empty stack has none, so what joins it keeps its own
            }

            var units = Count + joining.Count;
            var sum = (long)endsAt * Count + (long)joiningEndsAt * joining.Count;
            return (uint)((sum + units / 2) / units);
        }

        // ---------- Taking ----------

        /// <summary>Takes so many units out, or all there are if there are fewer. Both parts keep the clock of the stack.</summary>
        public ItemStack Take(int count, out ItemStack left)
        {
            var taken = WithCount(Math.Min(count, Count));
            left = WithCount(Count - taken.Count); // last, as in Join
            return taken;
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
    /// <summary>The kinds of items. Stored in the item assets: a number in use never changes.</summary>
    public enum ItemCategory : byte
    {
        None = 0,
        Material = 1,
        Component = 2,
        Weapon = 3,
        Helper = 4,
        Catalyst = 6 // 5 was in use once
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
using System;

namespace Armotheca.Inventory
{
    /// <summary>
    /// The clocks of a unit, by what happens when one ends. A unit has at most one of them by itself, and never the last. Several
    /// together are the clocks that a place holds up: one that is held up starts anew when the unit moves on. Stored in the
    /// inventory definitions: a number in use never changes. The names are parts of text keys.
    /// </summary>
    [Flags]
    public enum ClockKind : byte
    {
        None = 0,
        Setting = 1 << 0, // a paste or a melt becomes a lump
        Fading = 1 << 1, // a condition goes
        Thinning = 1 << 2, // bound smoke is gone
        Dying = 1 << 3, // an ember is out
        Bursting = 1 << 4 // it goes off; something else has to start this one
    }
}
```

The other files of items:

| File | What it holds |
| --- | --- |
| `Core/Data/ItemDefinition.cs` | What every unit of one item shares, or a name for a material with a condition and the material it stands for; makes a fresh unit |
| `Core/Data/ItemCatalog.cs` | Every item and every modifier: the lookup by ID and by place, and the hash |
| `Core/Data/ModifierDefinition.cs`, `Core/Domain/ModifierGroup.cs` | What a modifier is, and its group |
| `Core/Domain/StableHash.cs` | A number for some content that is the same in every process and on every platform |
| `Core/Data/ItemLook.cs` | The white-block looks a definition chooses from |
| `Core/Domain/HelperKind.cs` | Which of the three helpers an item is |
| `Inventory/Domain/MaterialRules.cs` | How a material is moved and what it is kept in, what a recipe matches, and laying conditions |
| `Inventory/Domain/ClockRules.cs` | The one clock of a unit: which it has, starting and stopping it, and what is left of a unit or a stack when it ends |
| `Core/Domain/ItemStackPacker.cs` | How a unit and a stack are written to the network and read from it, and the link to the catalog that this needs |
| `Inventory/Data/MaterialSettings.cs` | The lengths of the clocks |
| `Inventory/Data/WhiteBlockSettings.cs` | The type of the asset `Settings_WhiteBlockShapes`: the three meshes and the one material of the white blocks, and the adding of one block |
| `Inventory/Data/WhiteBlock.cs` | One block of a look: its shape, place, size and turn |
| `Inventory/View/WhiteBlockLooks.cs` | The blocks every look is made of, as a table |
| `Inventory/View/WhiteBlockItemPresenter.cs` | Decides which look a unit has and builds it |
| `Editor/Items/ModifierTable.cs`, `ModifierRow.cs` | The table of the modifiers that are in the game ([_Crafting_Module › Data](../Crafting/_Crafting_Module.md#data)) |
| `Editor/Items/ItemTable.cs` | The one table of every item, in the order of the list; a name takes from its plain material what its row leaves out |
| `Editor/Items/ItemRow.cs` | A row of the table, and the short ways to write one, with the stack size by kind |
| `Editor/Items/ItemBuilder.cs` | Writes the definitions, the catalog and the names from the table |
| `Editor/DefinitionAssets.cs` | What the builders of definitions share: finding or making an asset, its fields, the catalog, and deleting what has no row |
| `Editor/Items/IsExternalInit.cs` | What the compiler needs for the records of the table |

---

## Testing Notes

- **EditMode (`MaterialStateTests`):** shape and container or vessel of every state; a lump and a frozen liquid are solids without a container, and only a liquid freezes; a material that drifts; the clock of every state and that a condition takes it over; a running clock is the unit's own unless the unit bursts; one condition fades at a time and none under a seal; what is no material has no state, shape, container, condition, lump or clock, whatever is called on it; a fresh unit of every category.
- **EditMode (`MaterialTests`):** a condition is laid beside a seal and stops the clock; what a recipe matches, and that one for a plain material refuses every condition that fades; a clock starts at its full length and one that runs goes on; the lengths are those of the balancing sheet, read from the doc; a clock that is not the unit's own; only what bursts can be set off; every outcome of `Settle`, a frozen liquid that thaws; `Soften`.
- **EditMode (`ItemStackTests`):** there is no stack of no unit or of no units; which units are equal, and that the clock does not count; two stacks are equal when the unit with its clock and the count are, and comparing them makes no garbage; an empty, a single and a large stack and a unit with conditions, a lump and a clock come back from PurrNet's packer as they went in; an empty stack is one byte, and the ID of an item is not sent.
- **EditMode (`ItemStackJoinTests`):** the size of every kind; joining with equal and unequal numbers of units on each side, the rounding, ticks near the end of the range, one side or neither with a clock that runs, units that do not fit and keep their own clock, joining onto nothing, units that are not equal, among them Blasting Powder that is set off and powder that is not; taking some, all, more than there are and none; settling for every outcome with the count kept; no rule gives a stack over its size or loses a unit; the stack sizes are those of the balancing sheet.
- **EditMode (`ItemTests`):** two units are equal when everything about them is, and comparing them makes no garbage; the name a unit goes by; the hash is fixed, equal for equal content and different for any other definition or one more item; every item has an ID of its own, a category and a name; every name for a material with a condition stands for a plain material, and a plain one knows its names, the one with the most conditions first.
- **EditMode (`ItemListTests`):** the list of the design and the catalog say the same, in both directions ([Data](#data)). It and the test of the sheet are skipped where the docs do not lie beside the game; `DocsTables` reads the tables of a doc for both.
- **EditMode (`WhiteBlockTests`):** every item is built of white blocks without colliders; every container, a lump, a frozen liquid, a material that drifts, a pile and every look are their own; only a powder looks different while it is loose.
- **In a running game** items are tested with the inventories that hold them: [_Inventory_Module › Testing Notes](_Inventory_Module.md#testing-notes). The denial for other items: [_Networking_Module › Testing Notes](../Networking/_Networking_Module.md#testing-notes).

---

## Waits for Later Steps

What `master` holds of items and this branch does not ([Rebuild_Plan](../../Development_Phases/Rebuild_Plan.md#the-order)).

- **The tier, the colour and the icon of an item:** with Research, and with the art.
