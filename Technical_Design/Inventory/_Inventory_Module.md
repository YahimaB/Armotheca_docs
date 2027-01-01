---
id: _Inventory_Module
type: module
module: Inventory
namespace: Armotheca.Inventory
status: Draft
---

# Inventory Module

> **Design:** [_Inventory_System](../../GDD/02_Systems/Inventory/_Inventory_System.md) · **Map:** [_Module_Map](../_Module_Map.md) · **Overview:** [Technical Overview](../Technical_Overview.md)

**Contents:** [Scope](#scope) · [Class Diagram](#class-diagram) · [Technical Specifications](#technical-specifications) · [Architecture](#architecture--implementation-approaches) · [Inventories](#inventories) · [Moving](#moving) · [Clocks](#clocks) · [The Scene Inventory](#the-scene-inventory) · [Player Inventory](#player-inventory) · [Data](#data) · [Networking](#networking) · [Events](#events) · [Adding an Inventory](#adding-an-inventory) · [Test Content](#test-content) · [Reference Code](#unity-c-reference-code) · [Testing Notes](#testing-notes) · [Waits for Later Steps](#waits-for-later-steps) · [Open Technical Questions](#open-technical-questions)

## Scope

| GDD doc | Implemented in |
| --- | --- |
| [_Inventory_System](../../GDD/02_Systems/Inventory/_Inventory_System.md) | [Architecture](#architecture--implementation-approaches) |
| [M_Item](../../GDD/02_Systems/Inventory/M_Item.md) | [Items](Items.md) |
| [M_Item_Conditions](../../GDD/02_Systems/Inventory/M_Item_Conditions.md) | [Items › Material Conditions](Items.md#material-conditions), [Clocks](Items.md#clocks), [Mishaps](Items.md#mishaps), and the clock of a stack in [Stacks](Items.md#stacks); where a clock runs and who ends it: [Clocks](#clocks); a pile and a burst: [The Scene Inventory](#the-scene-inventory) |
| [_Item_List](../../GDD/03_Entities/Items/_Item_List.md) | [Items › Data](Items.md#data) |
| [M_Inventory](../../GDD/02_Systems/Inventory/M_Inventory.md) | [Inventories](#inventories), [Moving](#moving), [The Scene Inventory](#the-scene-inventory) |
| [M_Inventory_Player](../../GDD/02_Systems/Inventory/M_Inventory_Player.md) | [Player Inventory](#player-inventory) |
| [M_Material_Storage](../../GDD/02_Systems/Inventory/M_Material_Storage.md) | What a storage takes, keeps to and holds up: [Inventories](#inventories), [Data](#data); the storage itself: [_Interaction_Module › Storages](../Interaction/_Interaction_Module.md#storages) |
| [UI_Backpack](../../GDD/05_UI/Screens/UI_Backpack.md), [UI_Weapon_Slots](../../GDD/05_UI/Hud/UI_Weapon_Slots.md) | State and events here; the views in [_UI_Module › Backpack](../UI/_UI_Module.md#backpack) and [Weapon Slots](../UI/_UI_Module.md#weapon-slots) |

- [Items](Items.md): what a unit and a stack are in code: kinds, material states, containers, conditions, the pure rules of the clock and of stacks, the definitions and how a unit is shown.

The module holds the model of every inventory ([_Inventory_System › Every Inventory](../../GDD/02_Systems/Inventory/_Inventory_System.md#every-inventory)), and of the inventories themselves that of the scene and those of a player. What a player's press and hold do with them is Interaction's: [_Interaction_Module › Moving Units](../Interaction/_Interaction_Module.md#moving-units).

---

## Class Diagram

Simplified, in two parts: what an inventory is made of, and what moves units and ends clocks. The values of items and their rules are drawn in [Items](Items.md#class-diagram); the views and the test content are not drawn.

- **Members:** each is shown with its type, and a method with what it returns; what a method gives back besides is an `out` parameter. A method that returns `int` returns how many units moved.
- **Arrows:** inherits (a base class), implements (an interface), contains (a field of that type), holds many (a list of them), creates (makes objects of that type) and uses (calls it or takes it as a parameter).

### Inventories

```mermaid
classDiagram
    direction LR

    class SlotInventory {
        <<Domain>>
        NoSlot : int
        OnSlotChanged : event int
        OnFilterChanged : event
        SlotCount : int
        HeldClocks : ClockKind
        IsEmpty : bool
        StackAt(slot) ItemStack
        Accepts(unit, slot) bool
        SlotFor(unit) int
        RoomFor(unit) int
        CountOf(unit) int
        RefusalFor(unit) MoveRefusal
        TryFindFilled(out slot) bool
        Set(slot, stack) void
        Add(stack) ItemStack
    }
    class NetworkInventory {
        <<network module, Runtime>>
        Slots : SlotInventory
        Open(definition) void
        Open(slotCount, filter, heldClocks, place, keepsToFirst) void
    }
    class IClockedPlace {
        <<interface, Domain>>
        StackCount : int
        StackAt(index) ItemStack
        Keeps(index, unit) bool
        Set(index, stack) void
        PositionOf(index) Vector3
    }
    class IItemFilter {
        <<interface, Domain>>
        Accepts(unit, slot) bool
    }
    class ItemFilterDefinition {
        <<asset, Data>>
        Categories : ItemCategory[]
        States : MaterialState[]
        Items : ItemDefinition[]
        Raws : bool
        PerSlot : ItemFilterDefinition[]
    }
    class InventoryDefinition {
        <<asset, Data>>
        SlotCount : int
        Filter : ItemFilterDefinition
        HeldClocks : ClockKind
        KeepsToFirst : bool
    }
    class ClockKind {
        <<flags, Domain>>
        None
        Setting
        Fading
        Thinning
        Dying
        Bursting
    }
    class MoveRefusal {
        <<enum, Domain>>
        None
        NoUnit
        NotAccepted
        NoRoom
    }
    class PlayerInventory {
        <<Runtime>>
        WeaponSlots : SlotInventory
        Backpack : SlotInventory
        PlayerId : ulong
        Drop(backpackSlot, wholeStack) void
        EquipWeapon(backpackSlot) void
        StowWeapon(weaponSlot) void
    }
    class PlayerInventories {
        <<session service, Runtime>>
        Add(inventory) void
        Remove(inventory) void
        TryGet(playerId, out inventory) bool
    }
    class InventoryClock {
        <<session service, host>>
    }
    class NetworkModule {
        <<PurrNet>>
    }
    class AbstractInjectedNetworkBehaviour {
        <<Core>>
    }
    class ItemStack {
        <<struct, Core>>
    }

    NetworkModule <|-- NetworkInventory : inherits
    AbstractInjectedNetworkBehaviour <|-- PlayerInventory : inherits
    IClockedPlace <|.. SlotInventory : implements
    IItemFilter <|.. ItemFilterDefinition : implements

    SlotInventory o-- ItemStack : holds many
    SlotInventory *-- IItemFilter : contains
    SlotInventory *-- ClockKind : contains
    InventoryDefinition *-- ItemFilterDefinition : contains
    InventoryDefinition *-- ClockKind : contains
    ItemFilterDefinition o-- ItemFilterDefinition : holds many
    NetworkInventory *-- SlotInventory : contains
    PlayerInventory *-- NetworkInventory : contains
    PlayerInventories o-- PlayerInventory : holds many

    NetworkInventory ..> InventoryDefinition : uses
    NetworkInventory ..> InventoryClock : uses
    PlayerInventory ..> PlayerInventories : uses
    SlotInventory ..> MoveRefusal : uses
```

### Moving and Clocks

The boxes without members are those of the first part and of [Items](Items.md#class-diagram).

```mermaid
classDiagram
    direction LR

    class InventoryTransfer {
        <<session service, host>>
        AsManyAsFit : int
        Move(from, slot, count, to) int
        Swap(one, oneSlot, other, otherSlot) int
        Create(stack, to) int
        UseUp(from, slot, count) int
        Pick(loose, count, to) int
        Drop(from, slot, count, position) int
    }
    class InventoryClock {
        <<session service, host>>
        OnBurst : event Vector3
        OnSlidOff : event ItemStack, Vector3
        Watch(place) void
        Forget(place) void
        Tick() void
        SettleDue(place) void
        Arrive(stack, heldClocks) ItemStack
        SetOff(place, index, seconds) void
        Defuse(place, index) void
        RaiseBurst(position) void
    }
    class SceneInventory {
        <<session service, host>>
        Stacks : IReadOnlyList~LooseStack~
        IndexOf(loose) int
        Land(stack, position) LooseStack
        Lay(stack, position) LooseStack
        PushOut(from, to) void
    }
    class LooseStack {
        <<Runtime, pooled>>
        OnStackChanged : event
        Stack : ItemStack
        Position : Vector3
    }
    class LooseRules {
        <<static, Domain>>
        IsPile(unit) bool
        TryThrow(position, burst, reach, distance, out thrownTo) bool
    }
    class InventorySettings {
        <<asset, Data>>
        DropDistance : float
        JoinDistance : float
        TakeStackSeconds : float
        SweepSeconds : float
        BurstReach : float
        BurstThrow : float
    }
    class MaterialSettings {
        <<asset, Data>>
    }
    class ClockRules {
        <<static, Domain>>
    }
    class SlotInventory {
        <<Domain>>
    }
    class ItemStack {
        <<struct, Core>>
    }
    class IClockedPlace {
        <<interface, Domain>>
    }
    class PlayerInventory {
        <<Runtime>>
    }
    class AbstractInjectedNetworkBehaviour {
        <<Core>>
    }

    AbstractInjectedNetworkBehaviour <|-- LooseStack : inherits
    IClockedPlace <|.. SceneInventory : implements
    IClockedPlace <|.. SlotInventory : implements

    SceneInventory o-- LooseStack : holds many
    InventoryClock o-- IClockedPlace : holds many

    SceneInventory ..> LooseStack : creates
    PlayerInventory ..> InventoryTransfer : uses
    InventoryTransfer ..> SlotInventory : uses
    InventoryTransfer ..> SceneInventory : uses
    InventoryTransfer ..> InventoryClock : uses
    InventoryTransfer ..> LooseStack : uses
    InventoryClock ..> ClockRules : uses
    InventoryClock ..> MaterialSettings : uses
    SceneInventory ..> ItemStack : uses
    SceneInventory ..> InventoryClock : uses
    SceneInventory ..> LooseRules : uses
    SceneInventory ..> InventorySettings : uses
    PlayerInventory ..> InventorySettings : uses
    LooseStack ..> SceneInventory : uses
```

---

## Technical Specifications

- **Authority:** the host alone changes a slot or a loose stack. Every peer reads replicated stacks, and a client sends intents.
- **A move is one host call:** the units leave one place and are in the other when it returns. No state exists in which a unit is in both or in neither.
- **Clock check:** `InventoryClock` goes through what it watches ten times a second. A stack without a clock that has ended costs one comparison, and a check allocates nothing.
- **Load today:** up to four player inventories, five storages, and about a hundred loose stacks of test content.
- **Allocations:** none in a move, in a check of the clocks or in a question a prompt asks (`RoomFor`, `RefusalFor`, `CountOf`). A loose stack that lands takes an object from PurrNet's pool.
- **Dependencies:** `Armotheca.Inventory` references Core. Interaction, UI and the test tools reference it.

---

## Architecture & Implementation Approaches

### Selected: Approach A — One kind of inventory over a replicated list, one place that moves

**Key statements**
- A `SlotInventory` is one inventory: a slot count, an item filter, the clocks it holds up, and one `ItemStack` or none in each slot. It is plain C# over a list its owner hands in, and the one thing that moving, clocks, prompts and screens know.
- A `NetworkInventory` replicates one `SlotInventory`. It is a field of a networked component, and an owner declares one for each purpose: a player two, a station up to three.
- `SceneInventory` is the one inventory without slots: each stack in it is a `LooseStack`, an object of its own in the scene.
- An item filter is an `IItemFilter`. `ItemFilterDefinition` is the one that is data.
- `InventoryTransfer` is the only code that moves units between places. Units that did not exist before start in an inventory with its `Create`, or loose with `SceneInventory.Land`.
- `InventoryClock` is the only code that ends clocks. It does so for everything it watches, inventories with slots and the scene inventory alike, through `IClockedPlace`. It knows no kinds of inventories.
- The rules stay pure and in `Domain/`: what fits where (`SlotInventory`), what a clock is and does (`ClockRules`), which units are equal (`ItemValue.StacksWith`), what is special about a loose stack (`LooseRules`).

**Key decisions**
- Every inventory with slots differs only in values that are data, so one class serves them all, and a new kind of storage or station needs no inventory code.
- An inventory is a field and not a component: PurrNet replicates a `NetworkModule` where it is declared. Nothing has to be added to a prefab or wired there, and the inventories of an object are ready when the object is.
- The rules and the network are two classes, so the slots of a mob, which never replicate, follow the same rules, and `Domain/` stays free of PurrNet ([Network_Architecture §9](../Architectures/Network_Architecture.md#9-network-boundary)).
- Moving is where the rules meet: the filter, the room, two players at once, and the clock that starts, goes on or is held up. One service keeps them in one order.
- A stack that lies loose needs a place in the scene, a look and a target of its own and no slot, so the scene inventory is not forced into slots.
- A loose stack is an object and not a row of one list: PurrNet sends a whole list again after every change ([Network_Architecture §4](../Architectures/Network_Architecture.md#4-replication-primitives)), and a scene holds many.

### Rejected

- **Approach B — One holder class per kind, joined by an interface:** the shape of the build on `master`; replicating, filtering and moving were written once per kind.
- **Approach C — One table of all inventories in a session service:** spawned objects would hold only IDs, and one large replicated collection would change on every move.
- **Approach D — A named class for every kind of inventory, each made of groups of slots** (built until 2026-12-31): five of the seven classes would have added nothing to the base, and props that fit none of the seven had no class.
- **Approach E — Every loose stack as a row of one replicated list of the scene:** one object for all of them, but every drop and every pick would send the whole list, and a target needs an object of its own anyway.
- **Approach F — The rules of the slots inside the network module:** one class fewer, but the slots of a mob could not use them, and every test of a rule would need PurrNet.
- **Approach G — One inventory component, added to the object once for each purpose:** each has to be wired in the prefab, and components of one object start in no order that others can rely on.

---

## Inventories

- **`SlotInventory`** is what every reader and the two services see of an inventory: its slots, the stack in each, and whether a unit finds room.
- **`NetworkInventory`** is declared as a field and opened by its owner in `OnInjected` with an `InventoryDefinition`: `_backpack.Open(_backpackDefinition)`. The clock it needs is injected into it ([Dependency_Injection](../Core/Dependency_Injection.md#architecture--implementation-approaches)). From then on `Slots` is there on every peer. On the host it makes the slots and has them watched by `InventoryClock` until the owner despawns.
- **An inventory that follows from its owner** needs no asset: a second `Open` takes the slot count, the filter and the held clocks. It also takes the place in the scene where its units are, which is where they burst and slide off; without one that is the place of the owner. Without a filter it takes everything. A filter may change its answer from one time to the next, as that of a station does with its work, but it reads replicated state only.
- **An empty slot holds `ItemStack.None`,** so every slot keeps its place. The list under an inventory has all its slots from the start. Until the host's stacks have arrived a client reads every one as empty.
- **Room** (`RoomFor`) is counted over the slots the filter opens to the unit: what is free on stacks of equal units, and a whole stack for every free slot. The clock of the unit does not count for it. `RefusalFor` says why there is none, as a `MoveRefusal`: there is no unit (`NoUnit`), the filter refuses it or the inventory keeps to another material (`NotAccepted`), or no slot has room (`NoRoom`).
- **Adding** (`Add`) puts units on stacks of equal units first, in slot order, then into free slots, and gives back what did not fit. It joins with `ItemStack.Join`.
- **A filter is asked for one slot at a time,** so an inventory can keep a slot for each kind it takes. `ItemFilterDefinition` takes a unit that any of its lists names: categories, material states as `ItemValue.State` gives them, items, and every raw (`Raws`). With `PerSlot` set, only the filter of the slot decides. With nothing set it takes every item.
- **A filter by item takes a material under any condition,** because a unit points at its plain material ([Items › Items and Units](Items.md#items-and-units)).
- **Keeping to the first material** (`KeepsToFirst`) stands beside the filter: once something lies in such an inventory, `Accepts` opens its slots only to units of the same item as the first filled slot, whatever their conditions. `SlotInventory` asks this and not the filter, because it knows what it holds; a filter stays a question about a unit alone.
- **`OnSlotChanged`** is raised from the replicated list, so it comes once per change on every peer, the host included, and only when another stack lies there than before.
- **`OnFilterChanged`** is raised by whoever is the filter (`RaiseFilterChanged`), because only that knows. A filter that is data never changes.

Who has which inventories: [_Inventory_System › Every Inventory](../../GDD/02_Systems/Inventory/_Inventory_System.md#every-inventory). Built are those of a player ([Player Inventory](#player-inventory)), of the scene ([The Scene Inventory](#the-scene-inventory)), of the storages ([_Interaction_Module › Storages](../Interaction/_Interaction_Module.md#storages)) and of the stations ([_Processing_Module › Stations](../Processing/_Processing_Module.md#stations)).

---

## Moving

Every method of `InventoryTransfer` runs on the host. Each returns how many units moved. Where none moved, nothing has changed, so whoever wants the reason asks the inventory with `RefusalFor`.

- **One order for every move into an inventory:** settle what is due where the units come from and where they go (`InventoryClock.SettleDue`), once per move; work out what the units are once they have arrived (`Arrive`, with the clocks the target holds up); ask the target for the room; take as many units as fit out of the source; add them to the target.
- **What stays behind keeps the clock it had.** Only the units that move get the clock of the place they arrive at.
- **The count `InventoryTransfer.AsManyAsFit`** makes a move take all there is room for: a press and a hold use the same methods.
- **`Move`** takes units of one slot. Which stack of a backpack goes where is said by whoever moves it ([_Interaction_Module › Moving Units](../Interaction/_Interaction_Module.md#moving-units)).
- **`Swap`** lets two whole stacks change places where each slot takes the other's stack. One of the two may be free, which makes it a move into a named slot: a weapon into its weapon slot.
- **Into which of several inventories** a unit goes says `TakerRules`: the one with fewer units like it, and the first of them at a tie. What a player gives and what a line brings go by it.
- **`MoveOneInto`** takes one unit into exactly the slot that is named, where each slot is a place of its own, such as a perch or the cargo of a helper.
- **`Create`** makes units in an inventory; what does not fit is not made. New Blasting Powder joins powder there that is set off, with its clock: the product of a job that began before would be lost otherwise. **`UseUp`** takes units of one slot out for good, as they lie there: it settles nothing first, so whoever has just seen that they are what it needs uses those very units.
- **`Pick`** takes units of a loose stack into an inventory, and **`Drop`** lands units of a slot in the scene ([The Scene Inventory](#the-scene-inventory)).
- **Two at once:** the host carries out intents in the order they arrive. The second finds the stack gone or the room taken and moves nothing.
- **From a press to a settled stack:** Interaction → `InventoryTransfer.Pick` → `InventoryClock.Arrive` starts the clock → later `InventoryClock.Tick` → `ClockRules.Settle` → `SlotInventory.Set`.

---

## Clocks

The rules of a clock are pure and told with the items ([Items › Clocks](Items.md#clocks), [Mishaps](Items.md#mishaps)). This section says who calls them.

- **A clock starts on arriving.** `InventoryClock.Arrive` gives the stack as it is once it lies in a place that holds up given clocks: it starts the clock as [Items › Clocks](Items.md#clocks) tells (`ClockRules.Start`), which also clears one that is not the unit's own.
- **Held up:** `HeldClocks` are the kinds of clocks an inventory holds up, as a set of `ClockKind`. A stack that arrives there has that clock cleared, and it starts anew, at full length, when the stack moves on. `InventoryDefinition` holds them.
- **A stack whose clock has ended is settled before it moves or is joined,** so a paste that has set never joins a soft one. `Arrive` settles the stack that moves, and `SettleDue` everything that lies where it goes.
- **Ending:** `InventoryClock` goes through every `IClockedPlace` it watches and settles what is due with `ClockRules.Settle`. The place gets what is left; where nothing is left a slot is free and a loose stack is gone.
- **What a place no longer takes** ([M_Item_Conditions › What Leaves Its Place](../../GDD/02_Systems/Inventory/M_Item_Conditions.md#what-leaves-its-place)): when a clock has ended, `SettleDue` asks the place whether it keeps what is left (`IClockedPlace.Keeps`). A `SlotInventory` answers whether the slot accepts it: a backpack accepts everything, a Rack no liquid, the input of a station nothing that its work does not name. `SceneInventory` keeps everything but a liquid. Where the answer is no the slot is emptied; of a thawed block nothing is left, and anything else is told with `OnSlidOff`, which `SceneInventory` hears and lands. `Set` is a plain write and asks nothing.
- **A burst** is a stack whose clock ended as `ClockKind.Bursting`, once for the stack: `InventoryClock.OnBurst` tells where. A stack that bursts on landing goes off the same way, without ever lying loose (`RaiseBurst`).
- **What sets a stack off** in its place calls `SetOff`, and `Defuse` when the danger is over ([_Building_Module › Neighbours](../Building/_Building_Module.md#neighbours)).
- **Why a service:** a stack that changed only when somebody looked at it would look different on a client that shows it than on the host that owns it.

---

## The Scene Inventory

- **One `SceneInventory` for the session,** which has one scene. It is a plain service of the session's scope and exists on every peer, but only the host's holds anything.
- **It has no slots.** Each stack in it is a `LooseStack`: a networked object that replicates its stack and where it lies.
- **Units come in with `Land`,** from `InventoryTransfer.Drop` or as units that did not exist before, and go out with `InventoryTransfer.Pick`. Test content alone reaches past both ([Test Content](#test-content)).
- **Landing** (`Land`) is the whole of what becomes of units that come down: what is due in the scene is settled; a stack that bursts on landing goes off instead; the others arrive, with every clock running, on the ground below the position. They join the nearest loose stack of equal units within `JoinDistance` that has room, with the clocks shared as in a slot, and what does not fit lies as a stack of its own. `Land` returns the loose stack the units lie in, or nothing after a burst.
- **Every clock runs:** the scene inventory is an `IClockedPlace` over its loose stacks.
- **A frozen block that thaws** leaves nothing on the floor ([Clocks](#clocks)).
- **A pile** is a loose stack of a powder (`LooseRules.IsPile`): it has a look of its own, and how it is taken is Interaction's ([_Interaction_Module › Moving Units](../Interaction/_Interaction_Module.md#moving-units)).
- **A burst throws** every loose stack within `BurstReach` straight away from it by `BurstThrow` (`LooseRules.TryThrow`), onto the ground there ([M_Item_Conditions › A Burst](../../GDD/02_Systems/Inventory/M_Item_Conditions.md#a-burst)).
- **`Lay`** puts a stack exactly at a position as it is, joining nothing. `Land` ends in it. A stack laid without a running clock lies as if this were the place that made it, and gets its clock started when a unit lands on it or a player takes it.
- **Pooled:** `PF_LooseStack` is pooled in `Settings_NetworkPrefabs`. PurrNet empties the replicated values of a pooled object and their events when it despawns, so `LooseStack` and its view subscribe on every spawn and never in `Awake`.
- **`PushOut`** moves the loose stacks of one area of the floor into another, each as it is, when something is set down on them ([_Building_Module › Building](../Building/_Building_Module.md#building)).
- **`LooseStackView`** shows the unit that lies there through a `ShownUnit`, which builds the look with `WhiteBlockItemPresenter` and again only when the unit is another one to look at. However many units a stack holds, one is seen.

---

## Player Inventory

- **`PlayerInventory`** sits on `PF_Player` and holds the two inventories of the player ([Inventory › Player Inventory](../../GDD/06_Balancing/Inventory.md#player-inventory)).
- **The backpack grows with the team.** `TeamBackpacks`, one networked object on `Team`, has the step that the team has bought, and every `PlayerInventory` follows it. The replicated list has room for the largest backpack from the start, so nothing about it changes on the network; `SlotInventory.GrowTo` opens more of its slots. It only grows, so no stack loses its slot.
- **Whoever shows slots listens to `OnSlotCountChanged`** beside `OnSlotChanged`, or to `OnChanged`, which comes after either of them. On a client a stack can arrive before its slot is open: nobody hears of it until then, and it is told as the slot opens.
- **`WeaponSlots`** has a filter that answers for each slot, so the two slots take different weapons. `SlotFor(unit)` is the slot that takes a unit, or `SlotInventory.NoSlot`.
- **`Backpack`** has a filter that takes every item.
- **A target** moves units into `Backpack` and out of it with `InventoryTransfer`, on the host.
- **For the backpack screen,** the owner's three intents ([Networking](#networking)): a drop lands `DropDistance` in front of the character, equipping swaps the stack of a backpack slot with the weapon slot that takes it, and stowing moves the weapon of a slot into the backpack.
- **`PlayerInventories`** is the list of every player's inventory, on every peer. A target asks it for the inventory of the player who acts: on a client for the prompt, on the host for the move ([_Interaction_Module › Moving Units](../Interaction/_Interaction_Module.md#moving-units)).
- **A player who leaves** takes everything with them: the character despawns with its inventory, and its inventories are no longer watched. Nothing is dropped, so the inventory needs no lease.

---

## Data

| Definition (SO) | Field | Supplied by |
| --- | --- | --- |
| `InventoryDefinition` (`Inventory_Player_Backpack`, `Inventory_Player_WeaponSlots`) | `SlotCount`, `Filter` | [Inventory › Player Inventory](../../GDD/06_Balancing/Inventory.md#player-inventory) |
| `InventoryDefinition` (`Inventory_Storage_RawShelf`, `_Rack`, `_LiddedPot`, `_Bin`, `_Tank`) | `SlotCount` | [Inventory › Storage](../../GDD/06_Balancing/Inventory.md#storage) |
| `InventoryDefinition` (`Inventory_Station_Leftovers`) | All | [_Processing_Module › Data](../Processing/_Processing_Module.md#data) |
| Those of the storages | `Filter`, `KeepsToFirst` | [M_Material_Storage › The Five Storages](../../GDD/02_Systems/Inventory/M_Material_Storage.md#the-five-storages) |
| `InventoryDefinition` | `HeldClocks` | The clocks its owner's doc says it holds up: [M_Material_Storage › Clocks in a Storage](../../GDD/02_Systems/Inventory/M_Material_Storage.md#clocks-in-a-storage); none for a player |
| `ItemFilterDefinition` (`Filter_AnyItem`, `Filter_Player_WeaponSlots` with `Filter_Sword` and `Filter_WandOrStaff` for its two slots; `Filter_Raws`, `Filter_SolidsAndJars`, `Filter_Pastes`, `Filter_Powders`, `Filter_LiquidsAndEssences` for the storages) | `Categories`, `States`, `Items`, `Raws`, `PerSlot` | The item filter of each inventory in its owner's GDD doc |
| `InventorySettings` (`Settings_Inventory`) | `DropDistance` | [Inventory › Player Inventory](../../GDD/06_Balancing/Inventory.md#player-inventory) |
| `InventorySettings` | `BackpackUpgrades` | [Inventory › Backpack Upgrades](../../GDD/06_Balancing/Inventory.md#backpack-upgrades) |
| `InventorySettings` | `JoinDistance`, `TakeStackSeconds` | [Inventory › Scene Inventory](../../GDD/06_Balancing/Inventory.md#scene-inventory) |
| `InventorySettings` | `FillSeconds` | [Inventory › Storage](../../GDD/06_Balancing/Inventory.md#storage) |
| `InventorySettings` | `SweepSeconds`, `BurstReach`, `BurstThrow` | [Inventory › Mishaps](../../GDD/06_Balancing/Inventory.md#mishaps) |

The inventory and filter assets are in `Data/Inventory`, the settings in `Data/Settings`. `InventorySettings` has no defaults in code: the asset is the one copy of the sheet, and a test compares the two, as it does for the slot counts.

Runtime state:

- A stack has no identity of its own: it is told by its inventory and its slot, or by its `LooseStack`.

**Saving** ([_Core_Module › Saving](../Core/_Core_Module.md#saving)):

- **An inventory is saved by its owner,** with `SlotSaver`, slot by slot. Everything comes back into its slot as it was: no filter is asked and no clock started.
- **Sections of this module:** `backpacks` (the step of `TeamBackpacks`), `loose` (`LooseSave`, every loose stack with its position) and `players` (`PlayerSave`).
- **`PlayerSave`** remembers what each player has, by their key (`IPlayerKeys`). Who leaves is taken over into their entry, also in a session that is not saved, and who comes back gets it once. In an entry no clock runs.

---

## Networking

| Message | From → to | When | Carries |
| --- | --- | --- | --- |
| `PlayerInventory.Drop` | Owner → host | The drop button in the backpack | Backpack slot, whether the whole stack |
| `PlayerInventory.EquipWeapon` | Owner → host | A weapon is chosen in the backpack | Backpack slot |
| `PlayerInventory.StowWeapon` | Owner → host | A filled weapon slot is chosen | Weapon slot |

- **Authority:** the host. An intent names a slot; the host reads what lies there itself, so a slot that does not exist or is empty moves nothing.
- **Taking and giving at a target** arrive through Interaction's one intent ([_Interaction_Module › Networking](../Interaction/_Interaction_Module.md#networking)); Inventory knows no targets.
- **Replicated state:** one `SyncSlots<ItemStack>` per inventory with slots, and for a loose stack a `SyncVar<ItemStack>` and a `SyncVar<Vector3>` for where it lies.
- **Clocks:** a stack carries the tick at which its clock ends, and every peer counts down from it. Only the change at the end is sent.
- **Late join:** a joiner gets every inventory with its lists and every loose stack as an object, because all of it is replicated state.
- **Disconnect:** the leaver's character is despawned by PurrNet's rule, and its inventory with it.
- **Bandwidth:** a changed slot is sent once, and a joiner gets all slots of an inventory in one message ([Network_Architecture §4](../Architectures/Network_Architecture.md#4-replication-primitives)). A filled slot is a handful of bytes, an empty one a single byte ([Items › Stacks](Items.md#stacks)). A loose stack sends its stack when it changes and its place when it lands or is thrown. Nothing is sent while nothing moves.

---

## Events

| Event | Raised when | Consumed by |
| --- | --- | --- |
| `SlotInventory.OnSlotChanged` | Another stack lies in a slot, or its count or clock is another one; on every peer | The backpack screen and the weapon slots ([_UI_Module](../UI/_UI_Module.md#backpack)), `SlotsView` |
| `SlotInventory.OnFilterChanged` | The filter goes by something besides the slots, and that has changed; on every peer | The window of a station ([_UI_Module › Station Window](../UI/_UI_Module.md#station-window)) |
| `LooseStack.OnStackChanged` | The stack of a loose stack is another one; on every peer | `LooseStackView` |
| `InventoryClock.OnSlidOff` | Host: a stack is no longer what its place takes, and has left it; carries the stack and where | `SceneInventory`, which lands it |
| `InventoryClock.OnBurst` | Host: a stack burst; carries where | `SceneInventory`, which throws what lies around it |

---

## Adding an Inventory

1. **Its owner** is a component derived from `AbstractInjectedNetworkBehaviour`. It declares a `NetworkInventory` field and a serialized `InventoryDefinition` for each purpose, and opens each in `OnInjected`. The slots are there from then on, so the owner may fill them in `OnHostSpawned`.
2. **Its assets,** unless its values follow from the owner itself: an `InventoryDefinition` per inventory with the slot count, the filter, the held clocks and whether it keeps to its first material, from its owner's doc and sheet.
3. **Who moves:** its owner calls `InventoryTransfer`, and a target a player reaches offers a press and a hold through `UnitOptions` ([_Interaction_Module › Moving Units](../Interaction/_Interaction_Module.md#moving-units)).
4. **When it goes away,** its owner decides: it drops what it holds with `InventoryTransfer.Drop`, or lets it go with the object.
5. **A networked prefab** needs **Generate** on `Settings_NetworkPrefabs`.

`MaterialStorage` is the smallest example ([_Interaction_Module › Storages](../Interaction/_Interaction_Module.md#storages)).

---

## Test Content

Loose stacks to try the inventories with. Since the merchant sells raws they lie in the workshop only when a test, the bot or the menu **Armotheca › Test Session** of the Editor asks for them (`TestSession`). Their code is in `Armotheca.DevTools`, which a release build does not have: before one is made they leave the scene as the test targets do ([_Interaction_Module › Test Targets](../Interaction/_Interaction_Module.md#test-targets)).

- **`Test_LooseItems`** under `Test_Items` (`TestLooseItems`) lays loose stacks on the host. It replicates nothing itself: every stack is a `LooseStack`.
- **One unit of every item of the catalog** lies in rows behind the spawn points, in the catalog's order, as it was made: laid with `SceneInventory.Lay` without a running clock, so none runs until a player takes it.
- **A few stacks** lie on one side of the spawn points, as they were made, a pile among them, and **live stacks** on the other, laid with `SceneInventory.Land`, so their clocks run from the start: one for each way a clock ends, and a stack of several units. `TestLooseItem` lists both. Among the stacks are the raws that buildings cost.
- **A place is laid anew** some seconds after its stack is gone or has become something else, so the content stays there to try. What the stack has become is taken away first. This and the laying as made are the one place that changes the scene inventory without a landing or a pick.
- **No two places lie within the joining distance** of each other, so what is laid stays apart.

| File | What it holds |
| --- | --- |
| `DevTools/Items/TestLooseItems.cs` | The networked component of `Test_LooseItems`: lays the places on the host, looks after them a few times a second, and finds the stack of a place for a test |
| `DevTools/Items/TestLooseItem.cs` | What lies at the places besides the catalog's units: the stacks and the live ones |
| `DevTools/Items/TestLoosePlace.cs` | Host: one place, what was laid there last, and when it is laid anew |
| `DevTools/Items/TestLooseLayout.cs` | Where each place lies |
| `DevTools/Items/LooseStacks.cs` | Finds the loose stacks of the loaded scenes on any peer, for tests and the bot |
| `DevTools/TestSession.cs`, `TestSessionMenu.cs` | What makes a workshop to test in out of a running one: everything researched, the test items, gold; and the menu for it |
| `DevTools/Items/TestUnits.cs` | A unit of any item for the places and for tests: what keeps what it was made from is made of iron, verdant essence or Ironwood |
| `DevTools/Items/StackLines.cs` | Every loose stack and every filled slot of the players and the storages as a line of text, the same on the host and on a client for the same state |


---

## Unity C# Reference Code

The contracts of `Assets/_Project/Scripts/Inventory` that other modules implement, derive from or speak in, as they are built. The contracts of items are in [Items](Items.md#unity-c-reference-code).

```csharp
// Inventory/Domain/IItemFilter.cs
using Armotheca.Core;

namespace Armotheca.Inventory
{
    /// <summary>
    /// Which units an inventory takes. It may differ from slot to slot and from one time to the next, but not between the host and a
    /// client: it reads replicated state only.
    /// </summary>
    public interface IItemFilter
    {
        bool Accepts(in ItemValue unit, int slot);
    }
}
```

```csharp
// Inventory/Domain/MoveRefusal.cs
namespace Armotheca.Inventory
{
    /// <summary>Why nothing moved. The higher the number, the closer the move was: of several stacks that were tried, the highest one is told.</summary>
    public enum MoveRefusal : byte
    {
        None = 0,
        NoUnit = 1,
        NotAccepted = 2, // by the filter, or because the inventory keeps to another material
        NoRoom = 3
    }
}
```

```csharp
// Inventory/Domain/IClockedPlace.cs
using Armotheca.Core;
using UnityEngine;

namespace Armotheca.Inventory
{
    /// <summary>A place that holds stacks whose clocks can end. The host's InventoryClock goes through it.</summary>
    public interface IClockedPlace
    {
        int StackCount { get; }

        ItemStack StackAt(int index);

        /// <summary>
        /// Host: puts another stack in its place. Where nothing is left the place may drop the index, so whoever changes several goes
        /// through them from the last to the first.
        /// </summary>
        void Set(int index, in ItemStack stack);

        /// <summary>
        /// Whether what is left of the unit at this index after its clock has ended stays here. Asked while the unit still lies there as it was.
        /// </summary>
        bool Keeps(int index, in ItemValue unit);

        /// <summary>Where in the scene it goes off if it bursts, and lands if it does not stay.</summary>
        Vector3 PositionOf(int index);
    }
}
```

```csharp
// Inventory/Runtime/NetworkInventory.cs
using Armotheca.Core;
using UnityEngine;
using VContainer;

namespace Armotheca.Inventory
{
    /// <summary>
    /// An inventory on the network: replicates its stacks and has the host watch their clocks, from the spawn of its owner to the
    /// despawn. The owner is any AbstractInjectedNetworkBehaviour. It declares a readonly field for each inventory it has and calls one
    /// Open in OnInjected, which runs on every spawn; it has nothing else to do.
    /// </summary>
    public sealed class NetworkInventory : AbstractInjectedNetworkModule
    {
        /// <summary>The slots, on every peer. New ones each time the owner is spawned; null before the first time.</summary>
        public SlotInventory Slots { get; private set; }

        [Inject] private InventoryClock _clock;

        private readonly SyncSlots<ItemStack> _stacks = new();

        private Transform _place; // null: that of the owner

        // ---------- Every peer ----------

        /// <summary>
        /// One that is data. Its units are where its owner is. One that grows, when its owner says so (SlotInventory.GrowTo), is opened for the most
        /// slots it can ever have, and begins with those of the definition.
        /// </summary>
        public void Open(InventoryDefinition definition, int mostSlots = 0)
        {
            Open(Mathf.Max(definition.SlotCount, mostSlots), definition.SlotCount, definition.Filter, definition.HeldClocks, null, definition.KeepsToFirst);
        }

        /// <summary>
        /// One that follows from its owner. Without a filter it takes everything. The place is where in the scene its units are: what bursts
        /// goes off there, and what slides off lands there. Without one that is where the owner is.
        /// </summary>
        public void Open(int slotCount, IItemFilter filter, ClockKind heldClocks, Transform place = null, bool keepsToFirst = false)
        {
            Open(slotCount, slotCount, filter, heldClocks, place, keepsToFirst);
        }

        /// <summary>The list on the network keeps its length: a late joiner opens it with the same one, whatever has grown until then.</summary>
        private void Open(int mostSlots,
            int slotCount,
            IItemFilter filter,
            ClockKind heldClocks,
            Transform place,
            bool keepsToFirst)
        {
            _place = place;
            _stacks.Open(mostSlots);
            Slots = new SlotInventory(_stacks, filter, heldClocks, FindPosition, keepsToFirst, slotCount);
            _stacks.OnChanged += HandleStackChanged;
            if (isServer)
            {
                _clock.Watch(Slots);
            }
        }

        /// <summary>Also of one that was never opened, as that of a hearth at a station without one.</summary>
        public override void OnDespawned()
        {
            _stacks.OnChanged -= HandleStackChanged;
            _clock.Forget(Slots); // does nothing on a client, which watches none
        }

        private void HandleStackChanged(int slot)
        {
            Slots.RaiseSlotChanged(slot);
        }

        private Vector3 FindPosition()
        {
            return (_place ? _place : parent.transform).position;
        }
    }
}
```

The other files of the module, with their path from `Assets/_Project/Scripts`; the files of items are in the table of [Items](Items.md#unity-c-reference-code):

| File | What it holds |
| --- | --- |
| `Inventory/Domain/SlotInventory.cs` | One inventory with slots: reading it, the room and the refusal for a unit, adding and setting stacks |
| `Inventory/Domain/TakerRules.cs` | Which of several inventories takes a unit |
| `Inventory/Domain/LooseRules.cs` | What is special about a stack that lies loose: a pile, where a burst throws, and how several share an area |
| `Inventory/Domain/IInventoryOwner.cs` | Something in the scene that units lie in, for whoever takes it away |
| `Inventory/Data/InventoryDefinition.cs` | The type of an inventory asset: slot count, filter, the clocks it holds up, whether it keeps to its first material |
| `Inventory/Data/ItemFilterDefinition.cs` | The filter that is data: by category, state or item, every raw, or one filter per slot |
| `Inventory/Data/InventorySettings.cs` | The type of the asset `Settings_Inventory` |
| `Inventory/Runtime/InventoryTransfer.cs` | Host: every move, in one order |
| `Inventory/Runtime/InventoryClock.cs` | Host: ends the clocks of what it watches, tells a burst, and says what a stack is once it has moved to a place: its clock started or held up as the place says |
| `Inventory/Runtime/SceneInventory.cs` | Host: the loose stacks of the scene, landing, the ground, throwing, making room |
| `Inventory/Runtime/LooseStack.cs` | One loose stack on the network |
| `Inventory/Runtime/PlayerInventory.cs` | The two inventories of a player and the owner's three intents |
| `Inventory/Runtime/SlotSaver.cs`, `Domain/SavedSlot.cs` | An inventory as it is saved, and back |
| `Inventory/Runtime/PlayerSave.cs`, `PlayerEntries.cs` | Host: what the workshop remembers of each player |
| `Inventory/Runtime/LooseSave.cs` | Host: the loose stacks as they are saved |
| `Inventory/Runtime/TeamBackpacks.cs`, `Data/BackpackUpgrade.cs` | How large the backpacks of the team are, and one step of that |
| `Inventory/Runtime/PlayerInventories.cs` | Every player's inventory by player ID |
| `Inventory/View/LooseStackView.cs` | The look of a loose stack |
| `Inventory/View/SlotsView.cs` | The look of what lies in an inventory: one unit of each stack at the place of its slot |
| `Inventory/View/ShownUnit.cs` | One unit that is shown at a place, built anew only when it looks different; the two views above use it |
| `Inventory/InventorySessionInstaller.cs` | Registers for the session: the material and inventory settings, the white-block shapes, the presenter of items, the clock, the scene inventory with the prefab of a loose stack, the transfer, the list of player inventories, `TeamBackpacks`, and `SlotSaver` and `PlayerEntries` for the save |
| `Inventory/InventoryPlayerInstaller.cs` | Registers in the local player scope: the character's `PlayerInventory` |
| `Inventory/Armotheca.Inventory.asmdef` | The assembly of the module; references Core, PurrNet and VContainer |

---

## Testing Notes

- **The services in EditMode:** `InventoryHost` builds the clock, the transfer and the scene inventory in a container of its own, with the items and settings of the game and a clock the test sets.
- **EditMode (`ItemFilterTests`):** a filter with nothing set takes every item; it takes by category, by the state a material is in now and by item under any condition; it takes every raw and no other item; it takes what any of its lists names; it can differ from slot to slot.
- **EditMode (`SlotInventoryTests`):** a slot that is not there holds nothing; the room on equal stacks and in free slots, and only in the slots the filter opens; why an inventory takes nothing; how many equal units it holds; units go onto equal stacks first and then into the first free slot; a full one gives back what it was given; one that keeps to its first material takes only that, under any condition and as a lump, until it is empty again; no unit is lost and no stack is over its size.
- **EditMode (`InventoryTransferTests`):** units that join share their time and both parts of a split stack keep the clock; of more units than fit those that fit move; a refused move changes nothing, and the inventory says why; a move within one inventory; filling moves everything that is accepted and leaves the rest, and only one material into what keeps to its first; two stacks change places, and one of the two slots may be free; new units; units that are used up; a clock starts when a unit arrives and what stays does not start; a clock that was held up starts anew at full length; what has ended is settled before it joins, and what is gone by then does not move; taking powder away that is set off saves it.
- **EditMode (`InventoryClockTests`):** a place holds up the clocks it names and no other; what arrives with a clock that has ended is settled; nothing runs in what is Sealed; a stack changes when its tick is reached and not before, for every outcome; the check runs about ten times a second; the liquid of a thawed block stays only where it is accepted; anything else that is no longer accepted slides off and lies on the ground at its place; a stack that bursts is one burst where it lies; what is no longer watched does not change.
- **EditMode (`SceneInventoryTests`),** without a network, where a loose stack is a plain object: a dropped unit lies on the ground with its clock; what lands joins the nearest equal stack within the joining distance and shares its time, and what does not fit lies beside it; no clock runs in what lies as it was made until it is taken; as many units are picked up as fit, and whoever comes second gets nothing; a frozen block that thaws on the floor leaves nothing; Blasting Powder never lands and is one burst; a burst throws what lies within its reach straight away, but not to where there is no ground.
- **EditMode (`InventorySheetTests`):** `Settings_Inventory`, the slot counts and the filters of the player inventory are those of the balancing sheet, read from the doc, and every clock runs in the player inventory; so are those of the storages, each takes of every item of the catalog exactly what the design says, all but the Raw Shelf keep to their first material, and only the Lidded Pot holds a clock up. Skipped where the docs do not lie beside the game.
- **PlayMode (`LooseStackTests`, `StorageTests`):** a host alone, with real key presses: [_Interaction_Module › Testing Notes](../Interaction/_Interaction_Module.md#testing-notes). Besides what the buttons do they show that a clock stands still in the Lidded Pot and starts anew outside it, and that dropped Blasting Powder leaves nothing and throws the stack beside it.
- **PlayMode (`LooseItemsTests`):** every stack of the test content has a line of its own for the comparison of two processes, and a player can stand at the ends of every row; what was taken or has set is laid anew, and Molten Steel that is taken sets in the backpack at its time. **EditMode (`TestLooseLayoutTests`):** no two places lie within the joining distance of each other.
- **The backpack screen and the HUD:** [_UI_Module › Testing Notes](../UI/_UI_Module.md#testing-notes).
- **PlayMode, second process (`TwoPlayerInventoryTests`):** a guest that plays the bot's scenario `take` takes one unit of a loose stack: the host's stack holds one fewer and the guest's backpack, read on the host, holds that unit; when the client's process is killed the guest's inventory is gone and nothing has appeared in the scene. A guest that joins late with the scenario `stacks` writes the same line as the host for every loose stack that is not live and for every filled slot of the host, of a storage and of a station, a stack with a running clock among them, and writes the changed lines when the host takes another unit. A guest with the scenario `storage` picks the second stack of the Raw Shelf in its window: the host's shelf keeps the first, and the second lies in the guest's backpack.
- **Not tested:** two players who take the last unit at the same moment; a stack that a burst threw before a guest joined; the three intents of the backpack from a client; how many loose stacks a scene carries.

---

## Waits for Later Steps

What the module holds in the design of `master` and not here ([Rebuild_Plan](../../Development_Phases/Rebuild_Plan.md#the-order)).

- **The inventories of mobs and nodes,** each with its system ([_Inventory_System › Every Inventory](../../GDD/02_Systems/Inventory/_Inventory_System.md#every-inventory)).
- **A scene inventory for each scene,** and a directory that gives the one a position lies in: with the second scene, in Exploration. With it, the loose stacks of a scene that is discarded.
- **Loose units that go into the backpack of a player who walks over them:** with the first thing that drops such units.
- **Events for feedback** when a unit has moved or a clock has ended: with Feedback.

---

## Open Technical Questions

- **Mobs without an object.** A horde mob is a plain object on the host and too many to replicate a list each. Its inventory can be a `SlotInventory` over a plain list that never replicates, since nobody sees a mob's loot before it drops.
- **How many loose stacks a scene can hold** before the objects cost too much is not measured. The test content lays about a hundred.
