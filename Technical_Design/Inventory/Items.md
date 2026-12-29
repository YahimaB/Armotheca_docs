---
id: Items
type: topic
module: Inventory
status: Draft
---

# Items

> **Module:** [_Inventory_Module](_Inventory_Module.md) · **Design:** [M_Item](../../GDD/02_Systems/Inventory/M_Item.md) · [M_Item_Conditions](../../GDD/02_Systems/Inventory/M_Item_Conditions.md)

> **Designed on 2026-12-29.** Built on 2026-12-30: the kinds, `MaterialState`, `MaterialShape`, `MaterialContainer`, `ClockKind` and the renamed clock rules; their tests are written but not run. Still as in the build: fourteen conditions, units of helpers and catalysts made as materials, and `MaterialRules` in Core ([Implementation_Status](../../Development_Phases/Implementation_Status.md)).

**Contents:** [Problem](#problem) · [Technical Specifications](#technical-specifications) · [Architecture](#architecture--implementation-approaches) · [Items and Units](#items-and-units) · [Material States](#material-states) · [Material Containers](#material-containers) · [Material Conditions](#material-conditions) · [Clocks](#clocks) · [Mishaps](#mishaps) · [Data](#data) · [Networking](#networking) · [Reference Code](#unity-c-reference-code) · [Testing Notes](#testing-notes) · [Open Technical Questions](#open-technical-questions)

## Problem

Every system reads items: what a unit is, which state a material is in, what it is kept in, which conditions lie on it and when its clock ends. This topic gives that one shape in code, so that no module says anew what an item is. It covers the item itself and nothing about where a unit is: inventories, the service that ends clocks and the service that moves units are in [_Inventory_Module](_Inventory_Module.md).

It has to honour:

- the kinds of items and the rules for every unit ([M_Item › Items](../../GDD/02_Systems/Inventory/M_Item.md#items), [Units](../../GDD/02_Systems/Inventory/M_Item.md#units));
- the eight material states, Shaped and Shapeless ([M_Item › Material States](../../GDD/02_Systems/Inventory/M_Item.md#material-states));
- the material containers ([M_Item › Material Containers](../../GDD/02_Systems/Inventory/M_Item.md#material-containers));
- the four material conditions, the one clock and the mishaps ([M_Item_Conditions](../../GDD/02_Systems/Inventory/M_Item_Conditions.md));
- the lengths of the clocks ([Inventory › Clocks](../../GDD/06_Balancing/Inventory.md#clocks)).

---

## Technical Specifications

- **A unit is a value.** It is compared, replicated and saved everywhere, so it stays flat, small and immutable.
- **Rules are pure.** They take a unit, the catalog and a tick, and give a unit back. They hold no state and read no time of their own.
- **Enums that are replicated or saved** only ever get new members at the end.
- **IDs are strings,** as in the rest of the build. The 16-bit wire ID of [Data_Architecture §3](../Architectures/Data_Architecture.md#3-identity-and-the-definition-catalog) can replace them later in one place.

---

## Architecture & Implementation Approaches

### Selected: Approach A — A unit is a value, an item is a definition

**Key statements**
- A unit is one `ItemValue`: its category, its item ID, and for a material its conditions and the tick at which its clock ends.
- An item is an `ItemDefinition` in `ItemCatalog`: what every unit of it shares, such as its material state.
- Material state, material container and the Shaped or Shapeless side are read from a unit by `MaterialRules`; none of them is stored in the value.
- `MaterialRules` is the one place that lays a condition, starts or clears a clock, and settles a unit whose clock has ended.
- The value types and the catalog are in `Armotheca.Core`, because every module reads a unit. `MaterialRules` is in `Armotheca.Inventory`, with the services that call it.

**Key decisions**
- A condition can be laid on many materials, so conditions are data on the unit and not part of an ID.
- The design allows one timed thing per material, so one field for the clock is enough, and which property it ends follows from the unit.
- A material container follows from the state and from where the unit is, so storing it would only allow it to be wrong.

### Rejected

- **One item ID per named material:** heating, freezing and sealing would each need an ID per material, and a sealed or thawing copy of every one of them.
- **A list of conditions with a timer each:** variable length on the wire and in every comparison, for a case the design excludes.
- **A class per kind of item:** a unit would no longer be a value, and every slot and every RPC would carry a reference.

---

## Items and Units

- **`ItemCategory`** names the kinds of items: `Material`, `Component`, `Weapon`, `Helper`, `Letter`, `Catalyst`.
- **`ItemValue`** is one unit. A material uses `ItemId`, `StockId`, `Conditions` and `ClockEndsAt`; a component and a weapon use their `ItemPart`s; a helper, a letter and a catalyst use `ItemId`, and a helper its tier.
- **`ItemValue.None`** is no unit. It is what an empty slot holds.
- **`ItemDefinition`** is the item: its ID, its category, and for a material its state, whether it is a raw, whether it bursts, and the conditions it has from the moment it is made.
- **A named form** of a material, such as a Glowing Ingot, is a definition that names its material and its conditions. `ItemCatalog.FormOf` finds it for a unit, so the name and the look follow the conditions.
- **A unit is whole and has no identity of its own.** Two units with equal values are the same thing; what tells them apart is where they are.
- **`IsSameItem`** compares two units without their clocks and conditions: the question a filter asks when it keeps to one material. `Equals` compares everything.

---

## Material States

- **`MaterialState`** is the state of a material: `Solid`, `Flame`, `Paste`, `Molten`, `Powder`, `Liquid`, `Essence`, `Vapour`.
- **`MaterialRules.StateOf(unit)`** gives the state a unit is in now. It is the state of its definition, apart from two cases the design names: a lump and a frozen liquid are solids.
- **`MaterialShape`** says how a unit is moved: `Shaped`, `Shapeless`, or `None` for a flame and for what is not a material. `MaterialRules.ShapeOf(unit)` gives it from the state.
- **Only a material has a state.** For every other category `StateOf` gives `Solid` and `ShapeOf` gives `Shaped`, so a weapon or a helper is moved as a solid is.

---

## Material Containers

- **`MaterialContainer`** names what a unit is kept or carried in: `None`, `Pot`, `Sack`, `Jar`, `Ladle`, `Phial`, `EmberPot`.
- **`MaterialRules.ContainerOf(unit, loose)`** gives it. A container of its own follows from the state alone. A vessel is given only when `loose` is true: the unit is in a backpack or lies loose in a scene.
- **Nothing stores a container.** A view asks for it when it shows a unit, and no code creates, moves or removes one.
- **A powder that lies loose in a scene** is shown as a pile. `ContainerOf` still gives `Sack`, which is right in a backpack; the view of a `WorldItem` knows that its unit lies in a scene and shows the pile.

---

## Material Conditions

- **`MaterialConditions`** is a set of flags: `Hot`, `Cold`, `Charged`, `Sealed`, and `Set`, which is no condition of the design but marks a lump.
- **`MaterialRules.Lay(unit, conditions)`** lays conditions on a unit and takes off what they exclude: Hot and Cold exclude each other.
- **`MaterialRules.Matches(unit, itemId, conditions)`** is what a recipe asks: this material with exactly these conditions, where Sealed never gets in the way.
- **A condition that fades** is taken off by `Settle` when the clock ends; nothing else takes one off.

---

## Clocks

- **One clock:** `ItemValue.ClockEndsAt` is an absolute host tick, and 0 means that no clock runs.
- **Which clock a unit has** follows from the unit: a fading condition if it has one, else the clock of its state. `MaterialRules.ClockOf(unit)` gives it as a `ClockKind`: `None`, `Fading`, `Setting`, `Thinning` or `Dying`.
- **Sealed:** a Sealed unit has no clock, whatever else lies on it.
- **`MaterialRules.StartClock(unit, tick)`** gives a unit its clock at full length, from `MaterialSettings`. A unit without a clock of its own comes back with none.
- **`MaterialRules.ClearClock(unit)`** stops it. Who starts and who clears is not this topic's: [_Inventory_Module › Conditions and Clocks](_Inventory_Module.md#conditions-and-clocks).
- **`MaterialRules.Settle(unit)`** says what is left when a clock has ended, as a `ClockOutcome` and the unit that remains.

---

## Mishaps

| What ended | `ClockOutcome` | What `Settle` gives back |
| --- | --- | --- |
| A fading condition | `Changed` | The unit without that condition. A frozen liquid is a liquid again |
| A paste or a molten metal set | `Changed` | The unit with `Set`: a lump, a solid |
| Bound smoke thinned out, an ember died | `Gone` | No unit |
| A unit that bursts, with a clock running | `Burst` | No unit |

- **A lump is put right by its maker:** `MaterialRules.Soften(unit)` takes `Set` off again.
- **A unit that bursts** has no clock of its own, so any clock that runs on it is the short one that something beside it started. `MaterialRules.StartBurstClock(unit, tick)` starts it, and `ClearClock` saves the unit.
- **What happens around a mishap** is not this topic's: a thawed block that lay loose, a pile that is swept up and the push of a burst are told with the inventories and in Interaction.

---

## Data

| Definition (SO) | Field | Supplied by |
| --- | --- | --- |
| `ItemDefinition` | `ItemId`, `Category`, `State`, `IsRaw`, `Bursts`, the material and conditions of a form | [_Item_List](../../GDD/03_Entities/Items/_Item_List.md) |
| `MaterialSettings` | the length of each clock, the length of the burst clock | [Inventory › Clocks](../../GDD/06_Balancing/Inventory.md#clocks), [Processing › Stations](../../GDD/06_Balancing/Processing.md#stations) |

The definitions are generated from the table of the technology tree ([Tech_Tree_Data](../Processing/Tech_Tree_Data.md)).

---

## Networking

- A unit replicates as its value, wherever it is. Nothing in this topic sends anything by itself.
- The tick in `ClockEndsAt` is the host's. Every peer counts down from it, so a clock needs no messages while it runs.
- `ItemCategory`, `MaterialState` and `MaterialConditions` are part of the value on the wire and in saves.

---

## Unity C# Reference Code

**Status**
- `ItemValue`, `ItemPart`, `ModifierMark`, `ItemDefinition` and `ItemCatalog` are written out in [_Core_Module › Items and Materials](../Core/_Core_Module.md#items-and-materials). The code there still has the build's names and members; this list is what the design changes.
- `MatterState` there is `MaterialState` here.
- `MaterialConditions` there has fourteen conditions; here it has the four of the design and `Set`.
- `ItemCategory` there lacks `Helper`, `Letter` and `Catalyst`.
- `IsSameKind` there compares the conditions too; `IsSameItem` here does not.
- `MaterialRules` there is in Core and has `FitsBackpack`, which the design drops: a backpack takes any unit.

```csharp
using System;

namespace Armotheca.Core
{
    /// <summary>The kinds of items. Replicated and saved: append, never reorder.</summary>
    public enum ItemCategory : byte
    {
        None,
        Material,
        Component,
        Weapon,
        Helper,
        Letter,
        Catalyst
    }

    /// <summary>What a material is. Replicated and saved: append, never reorder.</summary>
    public enum MaterialState : byte
    {
        Solid,
        Flame,
        Paste,
        Molten,
        Powder,
        Liquid,
        Essence,
        Vapour
    }

    /// <summary>How a unit is moved: one at a time, or as a flow.</summary>
    public enum MaterialShape : byte
    {
        None,
        Shaped,
        Shapeless
    }

    /// <summary>What a unit of a material is kept or carried in. Never stored: it follows from the unit and from where it is.</summary>
    public enum MaterialContainer : byte
    {
        None,
        Pot,
        Sack,
        Jar,
        Ladle,
        Phial,
        EmberPot
    }

    /// <summary>What lies on a material on top of its state. Replicated and saved: append, never reorder.</summary>
    [Flags]
    public enum MaterialConditions : byte
    {
        None = 0,
        Hot = 1 << 0,
        Cold = 1 << 1,
        Charged = 1 << 2,
        Sealed = 1 << 3,
        Set = 1 << 4   // not a condition of the design: a paste or a melt that has gone hard
    }

    /// <summary>The one clock a unit can have.</summary>
    public enum ClockKind : byte
    {
        None,
        Fading,
        Setting,
        Thinning,
        Dying
    }
}
```

---

## Testing Notes

- **EditMode:** `StateOf` and `ShapeOf` for every state, a lump and a frozen liquid; `ContainerOf` for every state, kept and loose.
- **EditMode:** `Lay` takes off what the new condition excludes; `Matches` lets Sealed through and nothing else.
- **EditMode:** `ClockOf` for each condition and each state; a Sealed unit has none; `StartClock` gives the length of the sheet.
- **EditMode:** `Settle` for each row of the table of mishaps; `Soften` gives the unit back as it was.
- **Content:** every `ItemDefinition` has a category and, for a material, a state; every form names a material that exists.

---

## Open Technical Questions

- **Does `MaterialRules` move?** The design puts it into `Armotheca.Inventory` and leaves the values in Core. Until that assembly exists it can stay where it is; the rules do not change with the move.
- **A helper as a unit.** An imp, a pixie and a nixie have a tier, and a pixie has a line once it is set. Whether a helper's unit carries more than its item ID and its tier is not worked out.
- **A letter and a catalyst as units.** The build keeps letters in the order manager and catalysts as IDs in a ledger. Whether each becomes an `ItemValue` at once, or only gets its category now, is open.
- **The size of `MaterialConditions`.** The build's value is 16 bits wide and saved. Narrowing it changes the wire and the save format.
