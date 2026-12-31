---
id: _Crafting_Module
type: module
module: Crafting
namespace: Armotheca.Crafting
status: Draft
---

# Crafting Module

> **Design:** [_Crafting_System](../../GDD/02_Systems/Crafting/_Crafting_System.md) · **Map:** [_Module_Map](../_Module_Map.md) · **Overview:** [Technical Overview](../Technical_Overview.md)

**Contents:** [Scope](#scope) · [Technical Specifications](#technical-specifications) · [Architecture](#architecture--implementation-approaches) · [Parts](#parts) · [Stats and Quality](#stats-and-quality) · [Joining](#joining) · [Modifiers](#modifiers) · [Data](#data) · [Networking](#networking) · [Reference Code](#unity-c-reference-code) · [Testing Notes](#testing-notes) · [Waits for Later Steps](#waits-for-later-steps)

## Scope

| GDD doc | Implemented in |
| --- | --- |
| [M_Quality](../../GDD/02_Systems/Crafting/M_Quality.md) | [Stats and Quality](#stats-and-quality), [Parts](#parts) |
| [M_Assembly](../../GDD/02_Systems/Crafting/M_Assembly.md), [E_Assembly_Bench](../../GDD/03_Entities/Props/Workstations/E_Assembly_Bench/E_Assembly_Bench.md) | The rule here, [Joining](#joining); the bench in [_Processing_Module › The Bench](../Processing/_Processing_Module.md#the-bench) |
| [M_Weapon_Modifiers](../../GDD/02_Systems/Crafting/M_Weapon_Modifiers.md) | The rule here, [Modifiers](#modifiers); the work of a station in [_Processing_Module › Works](../Processing/_Processing_Module.md#works) |
| [M_Weapon_Naming](../../GDD/02_Systems/Crafting/M_Weapon_Naming.md) | [_UI_Module › Names of Units](../UI/_UI_Module.md#names-of-units); the words: [Data](#data) |
| Components ([E_Blade](../../GDD/03_Entities/Items/Components/E_Blade/E_Blade.md), [E_Core](../../GDD/03_Entities/Items/Components/E_Core/E_Core.md), [E_Hilt](../../GDD/03_Entities/Items/Components/E_Hilt/E_Hilt.md), [E_Short_Shaft](../../GDD/03_Entities/Items/Components/E_Short_Shaft/E_Short_Shaft.md), [E_Long_Shaft](../../GDD/03_Entities/Items/Components/E_Long_Shaft/E_Long_Shaft.md)) | [Parts](#parts) |
| Weapons ([E_Sword](../../GDD/03_Entities/Items/Weapons/E_Sword/E_Sword.md), [E_Wand](../../GDD/03_Entities/Items/Weapons/E_Wand/E_Wand.md), [E_Staff](../../GDD/03_Entities/Items/Weapons/E_Staff/E_Staff.md)) | [Joining](#joining) |

---

## Technical Specifications

- **Dependencies:** `Armotheca.Crafting` references Core and Inventory. Processing, which makes the components, stands above it.
- **The module is rules and one settings asset.** It has no component, no network object and no tick: what is made is made by a station.

---

## Architecture & Implementation Approaches

### Selected: Approach D — A unit points at what it was made from

**Key statements**
- `ItemValue` has one field more, `Make`: a reference to an immutable `ItemMake`. It is null on every item that does not keep what it was made from.
- `ItemMake` has one `ItemPart`, or for a weapon two: the foundation and the payload. An `ItemPart` is a stock, a Quality and up to two modifiers.
- A stock is an `ItemDefinition` and a modifier a `ModifierDefinition`, both as references, as a unit points at its item ([Items › Architecture](../Inventory/Items.md#architecture--implementation-approaches)). So a unit answers for itself, and no rule takes a catalog.
- What a stock gives a weapon is a field of the item itself: `BaseDamage` and `TreatmentLife` of `ItemDefinition`.
- Everything else about a weapon is worked out when it is asked for: its Quality, its Base Damage, its treatment life, its name. Nothing is stored twice.
- The values and definitions are in Core, because they are replicated and compared at a join. The rules are static classes here.
- Which two components make which weapon is a recipe of the bench ([_Processing_Module › The Bench](../Processing/_Processing_Module.md#the-bench)), not a table of its own.

**Key decisions**
- Nearly all units in the game are plain materials, so what only a few have must not make every slot larger.
- An `ItemMake` never changes, so many units can share one, and copying a unit copies a reference.
- A weapon keeps both parts whole, because a modifier goes into one of them and each holds only two.
- Two units are compared by what their makes say, not by which object they point at: the same weapon arrives on two peers as two objects.

### Rejected

- **Approach A — The parts as fields of `ItemValue`** (the build on `master`): two parts with a stock ID, a Quality and two marks each made every ingot more than twice as large, and the IDs needed a catalog in every rule.
- **Approach B — An item for each stock of a component** ("Star-steel Blade" as a row of the item list): 20 items for the components and 48 for the weapons, every new metal adds more, and Quality and modifiers would still need a place.
- **Approach C — A number for each crafted piece, and a replicated table of what they are:** a unit would have an identity, which nothing else in the game has, and the table would have to be cleaned up after every piece that is gone.

---

## Parts

- **`ItemDefinition.HasMake`** says whether the units of an item keep what they were made from: every component and weapon, and a material that comes in stocks (`ComesInStocks`: the Turned Shaft). A unit of such an item always has a make, and a unit of any other never has one: `ItemDefinition.NewUnit(make)` asserts it.
- **`ItemMake.Of(part)`** is for a component and a Turned Shaft, **`ItemMake.Of(foundation, payload)`** for a weapon.
- **A Turned Shaft** has a part with a stock and nothing else: no Quality, no modifiers.
- **`StacksWith`** of two units compares their makes too, so Turned Shafts of two timbers lie in two stacks.
- **The stock of a new part** is handed on (`WeaponRules.StockOf`): from a unit that has a stock that stock, from any other unit the item itself. So the timber goes from the log into the Turned Shaft and from there into the Hilt.

---

## Stats and Quality

Design: [M_Quality](../../GDD/02_Systems/Crafting/M_Quality.md).

- **`WeaponRules.QualityOf(unit)`** is the Quality of a component, or the average of both parts of a weapon ([M_Quality › The Two Stats](../../GDD/02_Systems/Crafting/M_Quality.md#the-two-stats)). `BaseDamageOf(unit)` and `TreatmentLifeOf(unit)` read the stock of the payload and of the foundation; of a loose component only the one it has.
- **`QualityRules`** has the range, which is part of the locked stat model and no balancing value, and gives the `QualityTier` of a Quality from the bands of `CraftingSettings`.
- **How a component gets its Quality** is the job of the station: [_Processing_Module › Strikes](../Processing/_Processing_Module.md#strikes).

---

## Joining

Design: [M_Assembly](../../GDD/02_Systems/Crafting/M_Assembly.md).

- **`WeaponRules.Join(weapon, foundation, payload)`** gives the unit of a weapon: both parts as they are.
- **`WeaponRules.CanJoin(foundation, payload)`** says whether they carry no two modifiers of one group. That their kinds fit is said by the recipe.

---

## Modifiers

Design: [M_Weapon_Modifiers](../../GDD/02_Systems/Crafting/M_Weapon_Modifiers.md).

- **`ModifierDefinition`** says what a modifier is: its ID, its group and its material. What it does in a fight will be Combat's.
- **`ModifierRules.RefusalFor(unit, modifier, intoPayload)`** says why it cannot be worked in: the part holds two of other groups, or the unit carries it already. `intoPayload` tells which part of a weapon is meant; of a component there is only one.
- **`ModifierRules.Fit(unit, modifier, intoPayload)`** gives the unit with it: the modifier of the same group goes, wherever it sits, and then the new one goes into the part that is meant. It puts the two of a part in the order of their groups, so units with the same modifiers are equal in whatever order they were worked in.
- **`ModifierRules.Find(unit, group)`** is what a unit carries of a group, from either part. The name, the details, the letters and later Combat ask it.
- **`ModifierRules.IsTreatment(group)`** says which groups fade.
- **Which material gives which modifier** is a field of the definition. No two modifiers of one station share a material; a test checks it.

---

## Data

| Definition (SO) | Field | Supplied by |
| --- | --- | --- |
| `ItemDefinition` | `BaseDamage` of a metal and an essence | [Crafting › Payload Damage](../../GDD/06_Balancing/Crafting.md#payload-damage) |
| `ItemDefinition` | `TreatmentLife` of a timber | [Crafting › Foundation Timber](../../GDD/06_Balancing/Crafting.md#foundation-timber) |
| `ItemDefinition` | `ComesInStocks` | [M_Quality › Stocks](../../GDD/02_Systems/Crafting/M_Quality.md#stocks) |
| `ModifierDefinition` (`Modifier_<ID>`) | `ModifierId`, `Group`, `Material` | [M_Weapon_Modifiers › The Modifiers](../../GDD/02_Systems/Crafting/M_Weapon_Modifiers.md#the-modifiers) |
| `CraftingSettings` (`Settings_Crafting`) | From which Quality on a tier begins | [Crafting › Quality Tiers](../../GDD/06_Balancing/Crafting.md#quality-tiers) |

- **The modifiers are written by the item builder** (**Armotheca › Build › Items**, [Items › Data](../Inventory/Items.md#data)) from `ModifierTable`, one row for each that is in the game, into definitions and into `ItemCatalog.Modifiers`.
- **The words of a stock and of a modifier** come from the same tables, as the keys `stock.<ItemId>`, `modifier.<ModifierId>` and, for the Element group, `modifier.<ModifierId>.word` ([M_Weapon_Naming](../../GDD/02_Systems/Crafting/M_Weapon_Naming.md)).

Runtime state: none of its own. A make lives in its unit, wherever that lies.

---

## Networking

- **A make goes with its unit** (`ItemStackPacker`, [Items › Networking](../Inventory/Items.md#networking)). Whether one follows is known from the item, which is sent first, so a plain unit does not say so and stays as small as it was.
- **A part** is the place of its stock in the catalog, its Quality and two modifiers, each as its place in the catalog plus one, 0 for none. A weapon is its two parts one after the other.
- **At a join** the hash of the catalog covers the stocks' constants and the modifiers, so two peers with different ones do not play together.

---

## Unity C# Reference Code

No other module implements or derives from a type of this one, so nothing is listed. The values and definitions that are in Core are listed in [Items](../Inventory/Items.md#unity-c-reference-code). The files, with their path from `Assets/_Project/Scripts`:

| File | What it holds |
| --- | --- |
| `Crafting/Domain/WeaponRules.cs` | Joining two parts, and the stats of what they give |
| `Crafting/Domain/ModifierRules.cs` | Whether a modifier goes into a part, and the unit that carries it then |
| `Crafting/Domain/FitRefusal.cs` | Why a modifier cannot be worked in |
| `Crafting/Domain/QualityRules.cs`, `QualityTier.cs` | The range of Quality, its average and its tiers |
| `Crafting/Data/CraftingSettings.cs` | The type of the asset `Settings_Crafting` |
| `Crafting/CraftingSessionInstaller.cs` | Registers in the session scope: `CraftingSettings` |
| `Crafting/Armotheca.Crafting.asmdef` | The assembly of the module; references Core, Inventory and VContainer |

---

## Testing Notes

- **EditMode (`CraftingTests`),** with the items of the game: the average of two Qualities and its rounding; the tier at each border; Base Damage and treatment life from the right part; what a weapon keeps of its parts.
- **EditMode (`ModifierRulesTests`):** a modifier that replaces the one of its group, also in the other part; a part that is full; one that is there already; that the order does not matter; which parts can be joined.
- **EditMode (`CraftingSheetTests`):** the modifiers, the stocks and their constants, the words and the tiers against the docs.
- **EditMode (`ItemMakeTests`):** units with equal makes are equal, and stack where their item does; a unit goes through the packer and comes back the same, plain and crafted; the catalog's hash changes with a constant and with a modifier.
- **In a running game** the module is tested with the stations that use it: [_Processing_Module › Testing Notes](../Processing/_Processing_Module.md#testing-notes).

---

## Waits for Later Steps

What `master` holds of the module and this branch does not ([Rebuild_Plan](../../Development_Phases/Rebuild_Plan.md#the-order)).

- **How much of a treatment is used up:** an `ItemPart` then needs for each modifier the number of expeditions it has been on, and the number of the last one that counted (`ModifierMark` of `master`). With Exploration.
- **What a modifier does:** `AttackModifierDefinition` of Combat, one for each `ModifierDefinition`.
- **A modifier of two materials:** `Material` becomes a list, and the work gets a third slot. With the first station that makes such a material.
- **Tier, ★ and what has to be researched before:** with Progression. What the team can make is worked out from the stations and is no data of a stock or a modifier ([_Processing_Module › What Can Be Made](../Processing/_Processing_Module.md#what-can-be-made)).
- **Saving a make:** with the step that brings saving back.
