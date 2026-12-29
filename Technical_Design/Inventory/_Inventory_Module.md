---
id: _Inventory_Module
type: module
module: Inventory
namespace: Armotheca.Inventory
status: Draft
---

# Inventory Module

> **Design:** [_Inventory_System](../../GDD/02_Systems/Inventory/_Inventory_System.md) · **Map:** [_Module_Map](../_Module_Map.md) · **Overview:** [Technical Overview](../Technical_Overview.md)

> **Designed on 2026-12-29 for review, not built.** There is no `Armotheca.Inventory` assembly yet. What the build has in its place: [Implementation_Status](../../Development_Phases/Implementation_Status.md) and the [build plan](../../Development_Phases/Build_Plan_Factory_And_Combat.md#left-for-later).

**Contents:** [Scope](#scope) · [Class Diagram](#class-diagram) · [Technical Specifications](#technical-specifications) · [Architecture](#architecture--implementation-approaches) · [Data](#data) · [Networking](#networking) · [Events](#events) · [Items and Units](#items-and-units) · [Conditions and Clocks](#conditions-and-clocks) · [Inventories](#inventories) · [The Scene Inventory](#the-scene-inventory) · [Player Inventory](#player-inventory) · [Reference Code](#unity-c-reference-code) · [Testing Notes](#testing-notes) · [Open Technical Questions](#open-technical-questions)

## Scope

| GDD doc | Implemented in |
| --- | --- |
| [M_Item](../../GDD/02_Systems/Inventory/M_Item.md) | [Items](Items.md) |
| [M_Item_Conditions](../../GDD/02_Systems/Inventory/M_Item_Conditions.md) | [Items › Material Conditions](Items.md#material-conditions), [Clocks](Items.md#clocks) and [Mishaps](Items.md#mishaps); starting and ending a clock: [Conditions and Clocks](#conditions-and-clocks) |
| [M_Inventory](../../GDD/02_Systems/Inventory/M_Inventory.md) | [Inventories](#inventories), [The Scene Inventory](#the-scene-inventory) |
| [M_Inventory_Player](../../GDD/02_Systems/Inventory/M_Inventory_Player.md) | [Player Inventory](#player-inventory) |
| [UI_Backpack](../../GDD/05_UI/Screens/UI_Backpack.md), [UI_Weapon_Slots](../../GDD/05_UI/Hud/UI_Weapon_Slots.md) | State and events here; views in [_UI_Module](../UI/_UI_Module.md) |

- [Items](Items.md): what a unit is in code: kinds, material states, containers, conditions, and the pure rules of the clock.

This module holds the seven inventory types of the design ([_Inventory_System › Every Inventory](../../GDD/02_Systems/Inventory/_Inventory_System.md#every-inventory)). The modules that own a station, a store, a pixie, a mob or a node put the fitting type on their prefab and give it its filters: [_Processing_Module](../Processing/_Processing_Module.md), [_Interaction_Module › Stores](../Interaction/_Interaction_Module.md#stores), [_Automation_Module](../Automation/_Automation_Module.md), [_Exploration_Module](../Exploration/_Exploration_Module.md).

---

## Class Diagram

Simplified: the types and the members that carry the design. The contracts are written out in [Reference Code](#unity-c-reference-code).

```mermaid
classDiagram
    direction LR

    class ItemValue {
        <<struct in Core>>
    }
    class IItemFilter {
        <<interface>>
    }
    class ItemFilterDefinition {
        <<ScriptableObject>>
    }
    class SlotGroupDefinition {
        <<ScriptableObject>>
        SlotCount
        Filter
        ClockPolicy
    }
    class SlotGroup {
        Definition
        Filter
        UnitAt(slot) ItemValue
        TryFindSlot(unit) slot or reason
        OnSlotChanged
    }
    class AbstractInventory {
        <<NetworkBehaviour>>
        Groups
    }
    class PlayerInventory {
        WeaponSlots
        Backpack
        Take(from, slot)
        Give(targets)
        Drop(slot)
        EquipWeapon(backpackSlot)
        StowWeapon(weaponSlot)
        SpillPowder()
        DropAll(withWeapons)
    }
    class MobInventory {
        LootSlots
        Fill(units)
        DropLoot()
    }
    class NodeInventory {
        YieldSlots
        Fill(units)
        DropYield(count)
    }
    class WorkstationInventory {
        InputSlots
        OutputSlots
        FuelSlots
    }
    class StorageInventory {
        StorageSlots
    }
    class TransportInventory {
        <<abstract>>
        CargoSlots
    }
    class PixieInventory
    class NixieInventory
    class SceneInventory {
        <<one per scene>>
        Drop(unit, position, autoCollect)
        Take(worldItem) ItemValue
    }
    class WorldItem {
        <<NetworkBehaviour>>
        Unit
        AutoCollect
    }
    class SceneInventoryDirectory {
        <<session service>>
        SceneAt(position) SceneInventory
    }
    class InventoryTransfer {
        <<host service>>
        TryMove(from, slot, to, toSlot)
        TryMoveFirstAccepted(from, targets)
        TrySwap(a, slotA, b, slotB)
        TryCreate(unit, to)
        TryCreateLoose(unit, scene, position, autoCollect)
        TryConsume(from, slot)
        TryDrop(from, slot, scene, position, autoCollect)
        TryPick(scene, worldItem, to)
        DropAll(inventory, scene, position, autoCollect)
        OnMoved
        OnRefused
    }
    class InventoryClock {
        <<host service>>
        Watch(units)
        Forget(units)
        RaiseBurst(position)
        OnSettled
        OnBurst
    }
    class MaterialRules {
        <<static, pure>>
        Settle(unit, tick)
        StartClock(unit, tick)
        ClearClock(unit)
    }

    AbstractInventory <|-- PlayerInventory
    AbstractInventory <|-- MobInventory
    AbstractInventory <|-- NodeInventory
    AbstractInventory <|-- WorkstationInventory
    AbstractInventory <|-- StorageInventory
    AbstractInventory <|-- TransportInventory
    TransportInventory <|-- PixieInventory
    TransportInventory <|-- NixieInventory
    AbstractInventory *-- "1..*" SlotGroup : its groups of slots
    SlotGroup o-- ItemValue : one unit per slot
    SlotGroup --> SlotGroupDefinition : slot count, filter
    SlotGroup --> IItemFilter
    SlotGroupDefinition --> ItemFilterDefinition
    IItemFilter <|.. ItemFilterDefinition
    SceneInventory *-- WorldItem : one per unit
    SceneInventoryDirectory --> SceneInventory
    PlayerInventory ..> InventoryTransfer
    PlayerInventory ..> SceneInventoryDirectory
    InventoryTransfer ..> SlotGroup : moves a unit
    InventoryTransfer ..> SceneInventory : drops and picks
    InventoryTransfer ..> MaterialRules : starts and clears clocks
    InventoryClock ..> SlotGroup : settles units
    InventoryClock ..> SceneInventory
    InventoryClock ..> MaterialRules
```

---

## Technical Specifications

- **Authority:** the host alone changes a slot. Clients read replicated slots and send intents.
- **Clock tick:** `InventoryClock` runs ten times a second on the host. A check is one comparison of ticks and allocates nothing.
- **Load:** under 200 inventories in a session; the largest group has as many slots as the largest store ([Processing › Storage](../../GDD/06_Balancing/Processing.md#storage)).
- **A move is atomic:** a unit leaves one slot and enters another in one host call. No state exists in which it is in both or in neither.
- **Dependencies:** `Armotheca.Inventory` references Core only. Interaction, Combat, Crafting, Progression, Processing, Automation, Orders, Exploration, Endgame, Market and UI reference it.

---

## Architecture & Implementation Approaches

### Selected: Approach A — Named inventories made of slot groups, one transfer service

**Key statements**
- A `SlotGroup` is one group of slots: a slot count, an item filter and a clock policy from its `SlotGroupDefinition`, and one `ItemValue` or nothing in each slot.
- An inventory is a component derived from `AbstractInventory` that owns one or more named slot groups. The module has one class for each inventory of the design.
- `SceneInventory` is the one inventory without slot groups: each unit in it is a `WorldItem` in the scene.
- An item filter is an `IItemFilter`. `ItemFilterDefinition` is the data-driven one; an owner whose filter follows its own state supplies its own.
- `InventoryTransfer` is the only code that moves, creates, uses up, drops or picks up a unit.
- `InventoryClock` ends the clocks of the units in every slot group and every scene inventory it watches. It knows no kinds of inventories.

**Key decisions**
- The design names seven inventories and gives each group of slots the same two parameters, so the classes carry the names and one `SlotGroup` carries the parameters.
- An item filter has to be data for a store and code for a station, so it is an interface with one data-driven implementation.
- Moving is where the rules meet: filter, free slot, two players at once, and the clock that starts anew or is held up. One service keeps them in one place.
- A unit that lies loose needs a transform of its own and no slot, so the scene inventory is not forced into the shape of a slot group.

### Rejected

- **Approach B — Keep one holder class per kind, joined by an interface:** the build's shape; saving, replicating and filtering stay written once per kind.
- **Approach C — One table of all inventories in a session service:** simplest to save, but spawned objects would hold only IDs, and one large replicated collection would change on every move.
- **Approach D — One generic inventory component for everything:** the first version of this design; the owner of the game wants the inventories named, and the named classes give each owner a typed home for its groups.

---

## Data

| Definition (SO) | Field | Supplied by |
| --- | --- | --- |
| `SlotGroupDefinition` of the backpack and the weapon slots | `SlotCount`, `Filter` | [Inventory › Player Inventory](../../GDD/06_Balancing/Inventory.md#player-inventory) |
| `SlotGroupDefinition` of the groups of a station and a store | `SlotCount`, `Filter`, `ClockPolicy` | [Processing › Stations](../../GDD/06_Balancing/Processing.md#stations), [Processing › Storage](../../GDD/06_Balancing/Processing.md#storage); the assets belong to the owning module |
| `ItemFilterDefinition` | `Categories`, `States`, `ItemIds`, `KeepToFirst`, and `PerSlot`, a filter for each slot where the slots differ | The item filter of each group in its owner's GDD doc |
| `MaterialSettings`, which stays in Core beside `ItemCatalog` | clock lengths, sweep time, burst radius and push | [Inventory › Clocks](../../GDD/06_Balancing/Inventory.md#clocks), [Inventory › Mishaps](../../GDD/06_Balancing/Inventory.md#mishaps) |

Runtime state:

- A unit is an `ItemValue`, a flat immutable value from Core. It has no identity of its own: a unit is told by its inventory, its slot group and its slot, or by its `WorldItem`.
- An inventory is told over the network by its `NetworkBehaviour`; a slot group by its index in the inventory; a slot by its index in the group.
- A save of a slot group is its list of `ItemValue`s. Which inventories are saved is decided by their owners.

---

## Networking

- **Replication:** the units of every slot group replicate to all clients; a unit in a scene inventory replicates as its `WorldItem`.
- **Intents of the backpack screen:** `PlayerInventory` sends `Drop`, `EquipWeapon` and `StowWeapon` as ServerRpcs, and `SpillPowder` when the owner's client sees the movement that spills.
- **Taking and giving at a target** arrive through Interaction. It checks reach, line of sight and whether the target is busy, and then calls `PlayerInventory.Take` or `Give` on the host. Inventory knows no targets.
- **Two at once:** the host handles intents in the order they arrive. The second finds the slot empty or the target full, and its sender gets a refusal with a reason.
- **Clocks:** a unit carries the tick at which its clock ends, and every peer counts down from it. Only the change at the end is sent.
- **Late join:** a joining client receives the slots of every spawned inventory and the `WorldItem`s of the scene it is in.
- **A player leaves:** `PlayerInventory` implements `IPlayerBound` from Core, so Networking, which cannot reference this module, releases the player through that port. The release calls `DropAll(withWeapons: true)` before the character despawns.

---

## Events

| Event | Raised when | Consumed by |
| --- | --- | --- |
| `SlotGroup.OnSlotChanged` | A slot gets, loses or changes its unit, on every peer | UI: backpack, weapon slots, station displays |
| `InventoryTransfer.OnMoved` | A unit has moved, on the host | Feedback; owners that react to an arrival |
| `InventoryTransfer.OnRefused` | A move was refused; the event carries the `MoveRefusal` | UI: the reason on the prompt |
| `InventoryClock.OnSettled` | A clock ended: a condition faded, a paste set, a unit is gone | Feedback |
| `InventoryClock.OnBurst` | A unit burst; the event carries the position | The burst push in Interaction; feedback |

---

## Items and Units

What a unit is, its kinds, its material state, its container and its conditions: [Items](Items.md). Two things are the inventories' to say:

- **One way to show a unit:** `IItemPresenter.CreateVisual` builds the visual of a unit and puts the colour of the content into the body of its material container. Every view of an inventory and every `WorldItem` uses it.
- **A helper that is set** on a station or a perch stops being a unit: the owner takes it with `SlotGroup.Take` and keeps what it needs of it, and creates the unit again with `TryCreate` when a player takes it off.

---

## Conditions and Clocks

- **The rules are pure and told with the items:** which clock a unit has, how it starts and what is left when it ends ([Items › Clocks](Items.md#clocks), [Mishaps](Items.md#mishaps)). This section says who calls them.
- **A clock starts on entering.** `InventoryTransfer` calls `MaterialRules.StartClock` when a unit enters a slot group or a scene inventory that does not hold its clock up, and the unit was just created or was held up before. The output slots of a station hold up every clock, which is how a product waits where it was made.
- **Held up:** `SlotGroupDefinition.ClockPolicy`, an `ItemClockPolicy`, names the clocks a group holds up. A unit that enters has that clock cleared; it starts anew, at full length, when the unit moves on.
- **In use:** a job clears the clocks of the units it works on, in Processing.
- **Ending:** `InventoryClock` goes through what it watches and calls `MaterialRules.Settle`. The outcome decides what it does:

  | Outcome | In a slot | In a scene inventory |
  | --- | --- | --- |
  | Changed | `Replace` puts the settled unit into the slot | The `WorldItem` shows the settled unit; a block that thawed is despawned |
  | Gone | The slot is empty | The `WorldItem` is despawned |
  | Burst | The slot is empty, and `OnBurst` is raised at the position of the inventory | The `WorldItem` is despawned, and `OnBurst` is raised where it lay |

- **One raiser of a burst:** a unit that bursts when it is dropped never becomes a `WorldItem`; `SceneInventory.Drop` calls `InventoryClock.RaiseBurst` instead. That covers dropping, spilling and a player who leaves.
- **Why a service:** a unit that settled only when somebody looked at it would look different on a client that shows it than on the host that owns it, and a burst would wait for a witness.
- **A thawed block that lay loose** is despawned without leaving its liquid, and a powder that lies loose is shown as a pile ([M_Item_Conditions › Mishaps](../../GDD/02_Systems/Inventory/M_Item_Conditions.md#mishaps)).

---

## Inventories

- **`SlotGroup`** is what every reader and the two services see of a group: its slots, the unit in each, and whether a unit finds a slot.
- **An empty slot holds `ItemValue.None`,** so every slot keeps its place. The host fills the list to its slot count on spawn.
- **Finding a slot:** `TryFindSlot` asks the filter for each empty slot and gives the first that takes the unit. When there is none it says why, as a `MoveRefusal`: the filter refuses the unit, or no slot is free.
- **Keeping to the first material** is a filter with `KeepToFirst` ([M_Inventory › Item Filter](../../GDD/02_Systems/Inventory/M_Inventory.md#item-filter)): it compares substance and stock and ignores conditions and clocks.
- **A move may name its slot.** `TryMove` takes the first slot that fits, or the slot the caller names: a socket of a bench is one slot of its group, and a station moves a waiting unit to the slot of its running job inside one group.
- **Using a unit up** is `TryConsume`: a job that takes its units, a delivery, and a helper that is set and stops being a unit. Nothing leaves a slot another way.
- **`Replace(slot, unit)`** changes a unit where it lies: `InventoryClock` uses it for a settled unit, and whatever wears a unit down in its slot uses it.
- **`Resize(slotCount)`** is for a group whose size follows its owner's state. Units that no longer have a slot go into the scene inventory beside it.
- **`AbstractInventory`** registers its groups with `InventoryClock` when it spawns on the host and takes them away with `Forget` when it despawns.

The seven inventories:

| Class | Slot groups | Its owner supplies | What the class adds |
| --- | --- | --- | --- |
| `PlayerInventory` | `WeaponSlots`, `Backpack` | Nothing: both filters are data | [Player Inventory](#player-inventory) |
| `MobInventory` | `LootSlots` | The rolled drops, at spawn | `DropLoot()` puts every unit into the scene inventory where the mob died |
| `NodeInventory` | `YieldSlots` | The rolled yield, when the realm opens | `DropYield(count)` drops that many units beside the node; an empty one tells its owner that the node is used up |
| `WorkstationInventory` | `InputSlots`, `OutputSlots`, `FuelSlots` | The filters of all three groups: input and output follow the work the station is set to, fuel follows the state of its fire | Nothing: jobs and fires are Processing's |
| `StorageInventory` | `StorageSlots` | Nothing for a store: its filter is data and keeps to the first material. A prop that only keeps units of its own kind gives its own filter | Nothing |
| `TransportInventory`, as `PixieInventory` or `NixieInventory` | `CargoSlots`, one for each unit that is on its way | Nothing | The two subclasses differ in their filter, what is Shaped and what is Shapeless, and in their clock policy: a nixie inventory holds up every clock |
| `SceneInventory` | None | — | [The Scene Inventory](#the-scene-inventory) |

- **Who puts in and takes out** is not a property of an inventory. It is which code calls `InventoryTransfer`: a player's intent, a station's job, a pixie.
- **When an inventory goes away,** its owner decides: it calls `InventoryTransfer.DropAll`, or it keeps the component, as a store that is moved does.
- **From a press to a settled unit:** Interaction → `PlayerInventory.Take` → `InventoryTransfer.TryMove` → `MaterialRules.StartClock`; later `InventoryClock` → `MaterialRules.Settle` → `SlotGroup.Replace`.

---

## The Scene Inventory

- **One `SceneInventory` for each scene:** the hall, each void room and each realm.
- **`SceneInventoryDirectory`,** a session service, gives the scene inventory a position lies in. A character travels between scenes, so `PlayerInventory` asks it at the moment it drops something and keeps no scene of its own.
- **It has no slots.** `Drop(unit, position, autoCollect)` spawns a `WorldItem` that holds the unit, and `Take(worldItem)` gives the unit back and despawns the object.
- **Only `InventoryTransfer` calls the two,** through `TryDrop`, `TryPick`, `TryCreateLoose` and `DropAll`.
- **`AutoCollect`** marks a drop that goes into the backpack of a player who walks over it. A unit a player dropped is not marked, so its owner does not pick it up again at once.
- **A `WorldItem` shows its unit** in its material container. A powder is shown as a pile, and picking it up is the hold that sweeps it.
- **Clocks run:** a scene inventory is watched by `InventoryClock`.
- **A discarded scene** despawns its `WorldItem`s with it.

---

## Player Inventory

- **`PlayerInventory`** sits on the player prefab with its two slot groups ([Inventory › Player Inventory](../../GDD/06_Balancing/Inventory.md#player-inventory)).
- **`WeaponSlots`** has a filter that answers for each slot, so the two slots take different weapons.
- **`Backpack`** has a filter that takes any unit.
- **`Take(from, slot)`** moves a unit into the first free backpack slot; a `WorldItem` is taken with `TryPick`.
- **`Give(targets)`** calls `TryMoveFirstAccepted(Backpack, targets)`: the first unit in the backpack that one of the target's slot groups takes, asked in the order the target gives them.
- **`Drop(slot)`** puts the unit of a backpack slot into the scene inventory, in front of the player.
- **`EquipWeapon(backpackSlot)`** moves a weapon from the backpack into its weapon slot. Where the weapon slot is filled, `TrySwap` lets the two units change places.
- **`StowWeapon(weaponSlot)`** moves the weapon of a slot into the first free backpack slot.
- **`DropAll(withWeapons)`** empties the backpack into the scene inventory, and the weapon slots too when a player leaves the session.
- **`SpillPowder()`** drops every powder of the backpack as a pile. That it is every one is an assumption: the design leaves it open ([M_Inventory_Player › Open Questions](../../GDD/02_Systems/Inventory/M_Inventory_Player.md#open-questions)). It is called by Interaction ([_Interaction_Module › Vessels](../Interaction/_Interaction_Module.md#vessels)).

---

## Unity C# Reference Code

**Status**
- A sketch of the contracts for review. Nothing here is built, and the implementations are not written.

```csharp
using System;
using Armotheca.Core;
using UnityEngine;

namespace Armotheca.Inventory
{
    /// <summary>What a group of slots does to the clocks of the units in it. RunAll is the rule; an owner names what it holds up.</summary>
    [Flags]
    public enum ItemClockPolicy : byte
    {
        RunAll = 0,
        HoldSetting = 1 << 0,
        HoldFading = 1 << 1,
        HoldThinning = 1 << 2,
        HoldDying = 1 << 3,
        HoldAll = HoldSetting | HoldFading | HoldThinning | HoldDying
    }

    /// <summary>Why a unit found no slot.</summary>
    public enum MoveRefusal : byte
    {
        None,
        NoUnit,
        FilterRefuses,
        NoFreeSlot
    }

    /// <summary>Which units a group of slots takes. Asked for one slot at a time.</summary>
    public interface IItemFilter
    {
        bool Accepts(in ItemValue unit, int slot, SlotGroup group);
    }

    /// <summary>The two values of every group of slots, and its clock policy.</summary>
    [CreateAssetMenu(menuName = "Armotheca/Inventory/Slot Group Definition")]
    public class SlotGroupDefinition : ScriptableObject
    {
        [SerializeField] private int _slotCount;
        [SerializeField] private ItemFilterDefinition _filter;
        [SerializeField] private ItemClockPolicy _clockPolicy;

        public int SlotCount => _slotCount;
        public ItemFilterDefinition Filter => _filter;
        public ItemClockPolicy ClockPolicy => _clockPolicy;
    }

    /// <summary>One group of slots of an inventory, one unit in each. Only the host calls Put, Take, Replace and Resize.</summary>
    public sealed class SlotGroup
    {
        public int SlotCount { get; }
        public ItemClockPolicy ClockPolicy { get; }
        public Vector3 Position { get; }

        public event Action<int> OnSlotChanged;

        public ItemValue UnitAt(int slot);
        public bool TryFindSlot(in ItemValue unit, out int slot, out MoveRefusal refusal);
        public void Put(int slot, in ItemValue unit);
        public ItemValue Take(int slot);
        public void Replace(int slot, in ItemValue unit);   // a settled or worn unit; None empties the slot
        public void Resize(int slotCount);
    }
}
```

---

## Testing Notes

- **EditMode:** `MaterialRules` for each clock and each condition; `ItemFilterDefinition` for kinds, states, IDs and keeping to the first material; `TryFindSlot` on a full group and on a refusing filter, with the reason for each.
- **EditMode:** a transfer starts, clears and restarts a clock by the `ItemClockPolicy` of the two groups; a created unit gets its clock by the group it enters.
- **EditMode:** a paste sets after the same time in whichever inventory it lies; an ember vanishes from any inventory; a unit that bursts leaves its slot empty.
- **PlayMode:** two clients take the same unit in one frame, and exactly one backpack holds it; a client that joins late sees every slot; a player who leaves drops backpack and weapons; a mob that dies and a node that is struck drop the units their inventories held.

---

## Open Technical Questions

- **Mobs without an object.** A horde mob is a plain object on the host and too many to replicate a list each ([Horde](../Exploration/Horde.md)). Its mob inventory can be a host-side slot group that never replicates, since nobody sees a mob's loot before it drops; whether `MobInventory` then stays a `NetworkBehaviour` is open.
- **How a slot group replicates.** A `SyncList<ItemValue>` has to belong to a networked component. Whether a `SlotGroup` wraps a list declared in its inventory, or is a network module of its own, is not worked out.
- **A store's slots.** The largest store is a long list of slots that mostly hold the same value. Whether a group packs equal neighbours on the wire is open; units in a store can carry clocks that end at different times.
- **Raws on the hall's shelves and in the receiving baskets** are numbers in the build (`WorkshopStorage`), not units.
- **Raws in a filter:** a raw has no category of its own, so a filter for raws lists item IDs. A raw flag in `ItemFilterDefinition` may be better.
- **Props without an inventory of the seven:** the Assembly Bench, the Weapon Rack, the receiving baskets, the hall's shelves, the Outgoing Tube and the Aether Chute ([_Inventory_System › Open Questions](../../GDD/02_Systems/Inventory/_Inventory_System.md#open-questions)). Until the design says which each has, their modules use a `StorageInventory` or a `WorkstationInventory` as fits.
