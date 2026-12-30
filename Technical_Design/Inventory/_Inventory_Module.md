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
| [UI_Backpack](../../GDD/05_UI/Screens/UI_Backpack.md), [UI_Weapon_Slots](../../GDD/05_UI/Hud/UI_Weapon_Slots.md) | State and events here; the views in [_UI_Module › Backpack](../UI/_UI_Module.md#backpack) and [Weapon Slots](../UI/_UI_Module.md#weapon-slots) |

- [Items](Items.md): what a unit and a stack are in code: kinds, material states, containers, conditions, the pure rules of the clock and of stacks, the definitions and how a unit is shown.

The module holds the model of every inventory and two of the seven inventories of the design ([_Inventory_System › Every Inventory](../../GDD/02_Systems/Inventory/_Inventory_System.md#every-inventory)): the scene inventory and the player inventory. What a player's press and hold do with them is Interaction's: [_Interaction_Module › Moving Units](../Interaction/_Interaction_Module.md#moving-units).

---

## Class Diagram

Simplified, in two parts: what an inventory is made of, and what moves units and ends clocks. The values of items and their rules are drawn in [Items](Items.md#class-diagram); the views and the test content are not drawn.

- **Members:** each is shown with its type, and a method with what it returns; what a method gives back besides is an `out` parameter. A method that returns `int` returns how many units moved. The rules also take the catalog, which the signatures leave out.
- **Arrows:** inherits (a base class), implements (an interface), contains (a field of that type), holds many (a list of them), creates (makes objects of that type) and uses (calls it or takes it as a parameter).

### Inventories

```mermaid
classDiagram
    direction LR

    class SlotGroup {
        <<Domain>>
        NoSlot : int
        OnSlotChanged : event int
        SlotCount : int
        Clocks : ItemClockPolicy
        IsEmpty : bool
        StackAt(slot) ItemStack
        Accepts(unit, slot) bool
        SlotFor(unit) int
        RoomFor(unit) int
        RoomFor(unit, out refusal) int
        RefusalFor(unit) MoveRefusal
        TryFindFilled(out slot) bool
        TryFindFirstFor(target, out slot, out refusal) bool
        MakeSlots() void
        Set(slot, stack) void
        Add(stack) ItemStack
    }
    class IClockedPlace {
        <<interface, Domain>>
        StackCount : int
        StackAt(index) ItemStack
        Set(index, stack) void
        PositionOf(index) Vector3
    }
    class IItemFilter {
        <<interface, Domain>>
        Accepts(unit, slot, catalog) bool
    }
    class ItemFilterDefinition {
        <<asset, Data>>
        Categories : ItemCategory[]
        States : MaterialState[]
        ItemIds : string[]
        PerSlot : ItemFilterDefinition[]
    }
    class SlotGroupDefinition {
        <<asset, Data>>
        SlotCount : int
        Filter : ItemFilterDefinition
        ClockPolicy : ItemClockPolicy
    }
    class ItemClockPolicy {
        <<flags, Domain>>
        RunAll
        HoldSetting
        HoldFading
        HoldThinning
        HoldDying
        HoldAll
    }
    class MoveRefusal {
        <<enum, Domain>>
        None
        NoUnit
        FilterRefuses
        NoRoom
    }
    class AbstractInventory {
        <<abstract, Runtime>>
        BuildGroups() void
        AddGroup(stacks, definition) SlotGroup
    }
    class ReplicatedSlots {
        <<internal, Runtime>>
        Group : SlotGroup
        Release() void
    }
    class PlayerInventory {
        <<Runtime>>
        WeaponSlots : SlotGroup
        Backpack : SlotGroup
        PlayerId : ulong
        Take(from, slot, count, out refusal) int
        Take(loose, count, out refusal) int
        GiveFirst(count, to, out refusal) int
        GiveAll(to, out refusal) int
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
    class StackRules {
        <<static, Domain>>
    }
    class AbstractInjectedNetworkBehaviour {
        <<Core>>
    }
    class ItemStack {
        <<struct, Core>>
    }

    AbstractInjectedNetworkBehaviour <|-- AbstractInventory : inherits
    AbstractInventory <|-- PlayerInventory : inherits
    IClockedPlace <|.. SlotGroup : implements
    IItemFilter <|.. ItemFilterDefinition : implements

    SlotGroup o-- ItemStack : holds many
    SlotGroup *-- IItemFilter : contains
    SlotGroup *-- ItemClockPolicy : contains
    SlotGroupDefinition *-- ItemFilterDefinition : contains
    SlotGroupDefinition *-- ItemClockPolicy : contains
    ItemFilterDefinition o-- ItemFilterDefinition : holds many
    AbstractInventory o-- ReplicatedSlots : holds many
    ReplicatedSlots *-- SlotGroup : contains
    PlayerInventory *-- SlotGroup : contains
    PlayerInventories o-- PlayerInventory : holds many

    AbstractInventory ..> SlotGroup : creates
    AbstractInventory ..> SlotGroupDefinition : uses
    AbstractInventory ..> InventoryClock : uses
    PlayerInventory ..> PlayerInventories : uses
    SlotGroup ..> MoveRefusal : uses
    SlotGroup ..> StackRules : uses
```

### Moving and Clocks

The boxes without members are those of the first part and of [Items](Items.md#class-diagram).

```mermaid
classDiagram
    direction LR

    class InventoryTransfer {
        <<session service, host>>
        AsManyAsFit : int
        Move(from, slot, count, to, out refusal) int
        MoveFirst(from, count, to, out refusal) int
        MoveAll(from, to, out refusal) int
        Swap(one, oneSlot, other, otherSlot, out refusal) int
        Create(stack, to, out refusal) int
        Pick(loose, count, to, out refusal) int
        Drop(from, slot, count, position, out refusal) int
        CreateLoose(stack, position) LooseStack
    }
    class InventoryClock {
        <<session service, host>>
        OnBurst : event Vector3
        Watch(place) void
        Forget(place) void
        Tick() void
        SettleDue(place) void
        Arrive(stack, policy) ItemStack
        RaiseBurst(position) void
    }
    class SceneInventory {
        <<session service, host>>
        Stacks : IReadOnlyList~LooseStack~
        IndexOf(loose) int
        Land(stack, position) LooseStack
        Lay(stack, position) LooseStack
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
        BurstsOnLanding(unit) bool
        LeftOf(before, after) ItemStack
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
    class ArrivalRules {
        <<static, Domain>>
        Arrive(stack, policy, settings, clock) ItemStack
    }
    class StackRules {
        <<static, Domain>>
    }
    class ClockRules {
        <<static, Domain>>
    }
    class SlotGroup {
        <<Domain>>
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
    IClockedPlace <|.. SlotGroup : implements

    SceneInventory o-- LooseStack : holds many
    InventoryClock o-- IClockedPlace : holds many

    SceneInventory ..> LooseStack : creates
    PlayerInventory ..> InventoryTransfer : uses
    InventoryTransfer ..> SlotGroup : uses
    InventoryTransfer ..> SceneInventory : uses
    InventoryTransfer ..> InventoryClock : uses
    InventoryTransfer ..> StackRules : uses
    InventoryTransfer ..> LooseStack : uses
    InventoryClock ..> ArrivalRules : uses
    InventoryClock ..> StackRules : uses
    InventoryClock ..> ClockRules : uses
    ArrivalRules ..> StackRules : uses
    ArrivalRules ..> ClockRules : uses
    ArrivalRules ..> MaterialSettings : uses
    SceneInventory ..> InventoryClock : uses
    SceneInventory ..> StackRules : uses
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
- **Load today:** up to four player inventories, and about a hundred loose stacks of test content.
- **Allocations:** none in a move, in a check of the clocks or in a question a prompt asks (`RoomFor`, `RefusalFor`, `TryFindFirstFor`). A loose stack that lands takes an object from PurrNet's pool.
- **Dependencies:** `Armotheca.Inventory` references Core. Interaction, UI and the test tools reference it.

---

## Architecture & Implementation Approaches

### Selected: Approach A — Groups of slots over replicated lists, one place that moves

**Key statements**
- A `SlotGroup` is one group of slots: a slot count, an item filter and a clock policy, and one `ItemStack` or none in each slot. It is plain C# over a list its owner hands in.
- An inventory on the network is a component derived from `AbstractInventory`. It declares one replicated list per group and builds a `SlotGroup` over each.
- `SceneInventory` is the one inventory without slots: each stack in it is a `LooseStack`, an object of its own in the scene.
- An item filter is an `IItemFilter`. `ItemFilterDefinition` is the one that is data.
- `InventoryTransfer` is the only code that moves, creates, drops or picks up units.
- `InventoryClock` ends the clocks of everything it watches, slot groups and the scene inventory alike, through `IClockedPlace`. It knows no kinds of inventories.
- The rules stay pure and in `Domain/`: what fits where (`SlotGroup`), what a clock does on arriving (`ArrivalRules`), which units are equal (`StackRules.AreEqual`), what is special about a loose stack (`LooseRules`).

**Key decisions**
- The design gives every group of slots the same two values, so one class carries them and the named inventories only say which groups they have.
- A slot group is not a networked object of its own, because PurrNet registers a replicated list in the component that declares it. The group gets the list, and `ReplicatedSlots` passes the list's changes on to it.
- Moving is where the rules meet: the filter, the room, two players at once, and the clock that starts, goes on or is held up. One service keeps them in one order.
- A stack that lies loose needs a place in the scene, a look and a target of its own and no slot, so the scene inventory is not forced into the shape of a slot group.
- A loose stack is an object and not a row of one list: PurrNet sends a whole list again after every change ([Network_Architecture §4](../Architectures/Network_Architecture.md#4-replication-primitives)), and a scene holds many.

### Rejected

- **Approach B — One holder class per kind, joined by an interface:** the shape of the build on `master`; replicating, filtering and moving were written once per kind.
- **Approach C — One table of all inventories in a session service:** spawned objects would hold only IDs, and one large replicated collection would change on every move.
- **Approach D — One generic inventory component for everything:** the owner of the game wants the inventories named, and a named class gives each owner a typed home for its groups.
- **Approach E — Every loose stack as a row of one replicated list of the scene:** one object for all of them, but every drop and every pick would send the whole list, and a target needs an object of its own anyway.
- **Approach F — A slot group as a network module of its own:** a group would know PurrNet, and `Domain/` stays free of it ([Network_Architecture §9](../Architectures/Network_Architecture.md#9-network-boundary)).

---

## Inventories

- **`SlotGroup`** is what every reader and the two services see of a group: its slots, the stack in each, and whether a unit finds room.
- **An empty slot holds `ItemStack.None`,** so every slot keeps its place. The host makes the slots when the inventory spawns (`MakeSlots`); until its stacks have arrived a client reads every slot as empty.
- **Room** (`RoomFor`) is counted over the slots the filter opens to the unit: what is free on stacks of equal units, and a whole stack for every free slot. The clock of the unit does not count for it. The same walk says why there is none, as a `MoveRefusal`: there is no unit, the filter refuses it, or no slot has room.
- **Adding** (`Add`) puts units on stacks of equal units first, in slot order, then into free slots, and gives back what did not fit. It joins with `StackRules.Join`.
- **`TryFindFirstFor(target)`** is the first slot, in order, whose stack another group accepts and has room for. The prompt on a client and the host's move both ask it, so they name the same stack. Of several refusals it tells the one that was closest to a move.
- **A filter is asked for one slot at a time,** so a group can keep a slot for each kind it takes. `ItemFilterDefinition` takes a unit that any of its lists names: categories, material states as `MaterialRules.TryGetState` gives them, item IDs. With `PerSlot` set, only the filter of the slot decides. With nothing set it takes every item.
- **A filter by item ID takes a material under any condition,** because a unit carries the ID of its plain material ([Items › Items and Units](Items.md#items-and-units)).
- **`AbstractInventory`** builds its groups when it is injected, on every peer; on the host it makes their slots and has them watched by `InventoryClock` until it despawns.
- **`OnSlotChanged`** is raised from the replicated list, so it comes once per change on every peer, the host included. PurrNet tells a change a second time; `ReplicatedSlots` leaves out a change to the stack that lies there already.

The inventories of the design:

| Class | Slot groups | State |
| --- | --- | --- |
| `PlayerInventory` | `WeaponSlots`, `Backpack` | Built: [Player Inventory](#player-inventory) |
| `SceneInventory` | None | Built: [The Scene Inventory](#the-scene-inventory) |
| The other five | As the design names them ([_Inventory_System › Every Inventory](../../GDD/02_Systems/Inventory/_Inventory_System.md#every-inventory)) | Not back: each is a subclass of `AbstractInventory` |

---

## Moving

Every method of `InventoryTransfer` runs on the host. One that moves units into a group returns how many moved, and says with a `MoveRefusal` why none did.

- **One order for every move into a group:** settle what is due where the units come from and where they go (`InventoryClock.SettleDue`), once per move; work out what the units are once they have arrived (`Arrive`, with the policy of the target); ask the target for the room and the refusal; take as many units as fit out of the source; add them to the target.
- **What stays behind keeps the clock it had.** Only the units that move get the clock of the place they arrive at.
- **The count `InventoryTransfer.AsManyAsFit`** makes a move take all there is room for: a press and a hold use the same methods.
- **`Move`** takes units of one slot. **`MoveFirst`** takes them from the first stack the target accepts and has room for: the press that gives. **`MoveAll`** goes through every slot: the hold that fills.
- **`Swap`** lets two whole stacks change places where each slot takes the other's stack. One of the two may be free, which makes it a move into a named slot: a weapon into its weapon slot.
- **`Create`** makes units in a group; what does not fit is not made.
- **`Pick`** takes units of a loose stack into a group, **`Drop`** lands units of a slot in the scene, and **`CreateLoose`** lands units that did not exist before; the last returns the loose stack they lie in ([The Scene Inventory](#the-scene-inventory)).
- **Two at once:** the host carries out intents in the order they arrive. The second finds the stack gone or the room taken and moves nothing.
- **From a press to a settled stack:** Interaction → `PlayerInventory.Take` → `InventoryTransfer.Pick` → `ArrivalRules.Arrive` starts the clock → later `InventoryClock.Tick` → `StackRules.Settle` → `SlotGroup.Set`.

---

## Clocks

The rules of a clock are pure and told with the items ([Items › Clocks](Items.md#clocks), [Mishaps](Items.md#mishaps)). This section says who calls them.

- **A clock starts on arriving.** `ArrivalRules.Arrive` gives the stack as it is once it lies in a place with a given policy: it starts the clock as [Items › Clocks](Items.md#clocks) tells (`ClockRules.Start`), which also clears one that is not the unit's own.
- **Held up:** `ItemClockPolicy` names the kinds of clocks an inventory holds up. A stack that arrives there has that clock cleared, and it starts anew, at full length, when the stack moves on. `SlotGroupDefinition.ClockPolicy` holds the policy of a group; the scene inventory and both groups of a player run every clock.
- **A stack whose clock has ended is settled before it moves or is joined,** so a paste that has set never joins a soft one. `Arrive` settles the stack that moves, and `SettleDue` everything that lies where it goes.
- **Ending:** `InventoryClock` goes through every `IClockedPlace` it watches and settles what is due with `StackRules.Settle`. The place gets what is left; where nothing is left a slot is free and a loose stack is gone.
- **A burst** is the outcome `Burst` of a stack, once for the stack: `InventoryClock.OnBurst` tells where. A stack that bursts on landing goes off the same way, without ever lying loose (`LooseRules.BurstsOnLanding`, `RaiseBurst`).
- **Why a service:** a stack that changed only when somebody looked at it would look different on a client that shows it than on the host that owns it.

---

## The Scene Inventory

- **One `SceneInventory` for the session,** which has one scene. It is a plain service of the session's scope and exists on every peer, but only the host's holds anything.
- **It has no slots.** Each stack in it is a `LooseStack`: a networked object that replicates its stack and where it lies.
- **Only `InventoryTransfer` puts in and takes out,** through `Drop`, `Pick` and `CreateLoose`. The one exception is test content ([Test Content](#test-content)).
- **Landing** (`Land`) is the whole of what becomes of units that come down: what is due in the scene is settled; a stack that bursts on landing goes off instead; the others arrive with the scene's policy, which runs every clock, on the ground below the position. They join the nearest loose stack of equal units within `JoinDistance` that has room, with the clocks shared as in a slot, and what does not fit lies as a stack of its own. `Land` returns the loose stack the units lie in, or nothing after a burst.
- **Every clock runs:** the scene inventory is an `IClockedPlace` over its loose stacks.
- **A frozen block that thaws** leaves nothing on the floor: `LooseRules.LeftOf` says what stays of a loose stack that has become another one.
- **A pile** is a loose stack of a powder (`LooseRules.IsPile`): it has a look of its own, and how it is taken is Interaction's ([_Interaction_Module › Moving Units](../Interaction/_Interaction_Module.md#moving-units)).
- **A burst throws** every loose stack within `BurstReach` straight away from it by `BurstThrow` (`LooseRules.TryThrow`), onto the ground there ([M_Item_Conditions › A Burst](../../GDD/02_Systems/Inventory/M_Item_Conditions.md#a-burst)).
- **`Lay`** puts a stack exactly at a position as it is, joining nothing. `Land` ends in it. A stack laid without a running clock lies as if this were the place that made it, and gets its clock started when a unit lands on it or a player takes it.
- **Pooled:** `PF_LooseStack` is pooled in `Settings_NetworkPrefabs`. PurrNet empties the replicated values of a pooled object and their events when it despawns, so `LooseStack` and its view subscribe on every spawn and never in `Awake`.
- **`LooseStackView`** shows the unit that lies there through a `ShownUnit`, which builds the look with `WhiteBlockItemPresenter` and again only when the unit is another one to look at. However many units a stack holds, one is seen.

---

## Player Inventory

- **`PlayerInventory`** sits on `PF_Player` with its two groups ([Inventory › Player Inventory](../../GDD/06_Balancing/Inventory.md#player-inventory)).
- **`WeaponSlots`** has a filter that answers for each slot, so the two slots take different weapons. `SlotFor(unit)` is the slot that takes a unit, or `SlotGroup.NoSlot`.
- **`Backpack`** has a filter that takes every item.
- **For a target,** on the host: `Take` moves units of a slot or of a loose stack into the backpack, `GiveFirst` moves units of the first stack a group accepts out of it, and `GiveAll` everything the group accepts.
- **For the backpack screen,** the owner's three intents ([Networking](#networking)): a drop lands `DropDistance` in front of the character, equipping swaps the stack of a backpack slot with the weapon slot that takes it, and stowing moves the weapon of a slot into the backpack.
- **`PlayerInventories`** is the list of every player's inventory, on every peer. A target asks it for the inventory of the player who acts: on a client for the prompt, on the host for the move ([_Interaction_Module › Moving Units](../Interaction/_Interaction_Module.md#moving-units)).
- **A player who leaves** takes everything with them: the character despawns with its inventory, and its groups are no longer watched. Nothing is dropped, so the inventory needs no lease.

---

## Data

| Definition (SO) | Field | Supplied by |
| --- | --- | --- |
| `SlotGroupDefinition` (`SlotGroup_Player_Backpack`, `SlotGroup_Player_WeaponSlots`) | `SlotCount`, `Filter` | [Inventory › Player Inventory](../../GDD/06_Balancing/Inventory.md#player-inventory) |
| `SlotGroupDefinition` | `ClockPolicy` | The clocks its owner's doc says it holds up; none for a player |
| `ItemFilterDefinition` (`Filter_AnyItem`, `Filter_Player_WeaponSlots` with `Filter_Sword` and `Filter_WandOrStaff` for its two slots) | `Categories`, `States`, `ItemIds`, `PerSlot` | The item filter of each group in its owner's GDD doc |
| `InventorySettings` (`Settings_Inventory`) | `DropDistance` | [Inventory › Player Inventory](../../GDD/06_Balancing/Inventory.md#player-inventory) |
| `InventorySettings` | `JoinDistance`, `TakeStackSeconds` | [Inventory › Scene Inventory](../../GDD/06_Balancing/Inventory.md#scene-inventory) |
| `InventorySettings` | `SweepSeconds`, `BurstReach`, `BurstThrow` | [Inventory › Mishaps](../../GDD/06_Balancing/Inventory.md#mishaps) |

The slot group and filter assets are in `Data/Inventory`, the settings in `Data/Settings`. `InventorySettings` has no defaults in code: the asset is the one copy of the sheet, and a test compares the two, as it does for the slot counts.

Runtime state:

- A stack has no identity of its own: it is told by its inventory, its group and its slot, or by its `LooseStack`.
- Nothing of an inventory is saved yet ([Waits](#waits-for-later-steps)).

---

## Networking

| Message | From → to | When | Carries |
| --- | --- | --- | --- |
| `PlayerInventory.Drop` | Owner → host | The drop button in the backpack | Backpack slot, whether the whole stack |
| `PlayerInventory.EquipWeapon` | Owner → host | A weapon is chosen in the backpack | Backpack slot |
| `PlayerInventory.StowWeapon` | Owner → host | A filled weapon slot is chosen | Weapon slot |

- **Authority:** the host. An intent names a slot; the host reads what lies there itself, so a slot that does not exist or is empty moves nothing.
- **Taking and giving at a target** arrive through Interaction's one intent ([_Interaction_Module › Networking](../Interaction/_Interaction_Module.md#networking)); Inventory knows no targets.
- **Replicated state:** one `SyncList<ItemStack>` per slot group, and for a loose stack a `SyncVar<ItemStack>` and a `SyncVar<Vector3>` for where it lies.
- **Clocks:** a stack carries the tick at which its clock ends, and every peer counts down from it. Only the change at the end is sent.
- **Late join:** a joiner gets every inventory with its lists and every loose stack as an object, because all of it is replicated state.
- **Disconnect:** the leaver's character is despawned by PurrNet's rule, and its inventory with it.
- **Bandwidth:** a change of a slot sends that change and, a tick later, the list of its group once more ([Network_Architecture §4](../Architectures/Network_Architecture.md#4-replication-primitives)), an empty slot as one byte ([Items › Stacks](Items.md#stacks)). A loose stack sends its stack when it changes and its place when it lands or is thrown. Nothing is sent while nothing moves.

---

## Events

| Event | Raised when | Consumed by |
| --- | --- | --- |
| `SlotGroup.OnSlotChanged` | Another stack lies in a slot, or its count or clock is another one; on every peer | The backpack screen and the weapon slots ([_UI_Module](../UI/_UI_Module.md#backpack)) |
| `LooseStack.OnStackChanged` | The stack of a loose stack is another one; on every peer | `LooseStackView` |
| `InventoryClock.OnBurst` | Host: a stack burst; carries where | `SceneInventory`, which throws what lies around it |

---

## Adding an Inventory

1. **The component** derives from `AbstractInventory`, declares one `SyncList<ItemStack>` and one serialized `SlotGroupDefinition` for each group, and calls `AddGroup` for each in `BuildGroups`.
2. **Its assets:** a `SlotGroupDefinition` per group with the slot count, the filter and the clock policy of its owner's doc and sheet.
3. **Who moves:** its owner calls `InventoryTransfer`, and a target a player reaches offers a press and a hold through `UnitOptions` ([_Interaction_Module › Moving Units](../Interaction/_Interaction_Module.md#moving-units)).
4. **When it goes away,** its owner decides: it drops what it holds with `InventoryTransfer.Drop`, or lets it go with the object.
5. **A networked prefab** needs **Generate** on `Settings_NetworkPrefabs`.

`TestStoreInventory` is the smallest example ([Test Content](#test-content)).

---

## Test Content

Until stations make units and realms give them, the `Workshop` scene holds loose stacks and one store to try the inventories with ([Rebuild_Plan › Step 5](../../Development_Phases/Rebuild_Plan.md#step-5-what-was-left-out)). Their code is in `Armotheca.DevTools`, which a release build does not have: before one is made they leave the scene as the test targets do ([_Interaction_Module › Test Targets](../Interaction/_Interaction_Module.md#test-targets)).

- **`Test_LooseItems`** under `Test_Items` (`TestLooseItems`) lays loose stacks on the host. It replicates nothing itself: every stack is a `LooseStack`.
- **One unit of every item of the catalog** lies in rows behind the spawn points, in the catalog's order, as it was made: laid with `SceneInventory.Lay` without a running clock, so none runs until a player takes it.
- **A few stacks** lie along one edge of the floor, as they were made, a pile among them, and **live stacks** along the other, laid with `InventoryTransfer.CreateLoose`, so their clocks run from the start: one for each way a clock ends, and a stack of several units. `TestLooseItem` lists both.
- **A place is laid anew** some seconds after its stack is gone or has become something else, so the content stays there to try. What the stack has become is taken away first. This and the laying as made are the one place that reaches past the transfer into the scene inventory.
- **No two places lie within the joining distance** of each other, so what is laid stays apart.
- **`Test_Store`** is a target whose inventory, `TestStoreInventory`, is the smallest there is: one group (`SlotGroup_Test_Store`, `Filter_Test_Store`). What it offers and shows: [_Interaction_Module › Test Targets](../Interaction/_Interaction_Module.md#test-targets).

| File | What it holds |
| --- | --- |
| `DevTools/Items/TestLooseItems.cs` | The networked component of `Test_LooseItems`: lays the places on the host, looks after them a few times a second, and finds the stack of a place for a test |
| `DevTools/Items/TestLooseItem.cs` | What lies at the places besides the catalog's units: the stacks and the live ones |
| `DevTools/Items/TestLoosePlace.cs` | Host: one place, what was laid there last, and when it is laid anew |
| `DevTools/Items/TestLooseLayout.cs` | Where each place lies |
| `DevTools/Items/LooseStacks.cs` | Finds the loose stacks of the loaded scenes on any peer, for tests and the bot |
| `DevTools/Items/StackLines.cs` | Every loose stack and every filled slot of the players as a line of text, the same on the host and on a client for the same state |


---

## Unity C# Reference Code

The contracts of `Assets/_Project/Scripts/Inventory` that other modules implement, derive from or speak in, as they are built. The contracts of items are in [Items](Items.md#unity-c-reference-code).

```csharp
// Inventory/Domain/IItemFilter.cs
using Armotheca.Core;

namespace Armotheca.Inventory
{
    /// <summary>Which units a group of slots takes. It may differ from slot to slot.</summary>
    public interface IItemFilter
    {
        bool Accepts(in ItemValue unit, int slot, ItemCatalog catalog);
    }
}
```

```csharp
// Inventory/Domain/ItemClockPolicy.cs
using System;

namespace Armotheca.Inventory
{
    /// <summary>
    /// Which clocks an inventory holds up. One that is held up starts anew when the unit moves on. Stored in the slot group assets: a
    /// number in use never changes.
    /// </summary>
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
        FilterRefuses = 2,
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

        /// <summary>Where in the scene it goes off if it bursts.</summary>
        Vector3 PositionOf(int index);
    }
}
```

```csharp
// Inventory/Runtime/AbstractInventory.cs
using System.Collections.Generic;
using Armotheca.Core;
using PurrNet;
using UnityEngine;
using VContainer;

namespace Armotheca.Inventory
{
    /// <summary>
    /// The inventory of something on the network, made of groups of slots. A subclass declares a replicated list and a definition for
    /// each group and adds them in BuildGroups. The host makes the slots and has their clocks watched.
    /// </summary>
    public abstract class AbstractInventory : AbstractInjectedNetworkBehaviour
    {
        [Inject] private ItemCatalog _items;
        [Inject] private InventoryClock _clock;

        private readonly List<ReplicatedSlots> _groups = new();

        // ---------- Every peer ----------

        protected override void OnInjected()
        {
            BuildGroups();
        }

        /// <summary>Calls AddGroup for each group of slots.</summary>
        protected abstract void BuildGroups();

        protected SlotGroup AddGroup(SyncList<ItemStack> stacks, SlotGroupDefinition definition)
        {
            var group = new SlotGroup(stacks, definition.SlotCount, definition.Filter, definition.ClockPolicy, _items, FindPosition);
            _groups.Add(new ReplicatedSlots(stacks, group));
            return group;
        }

        private Vector3 FindPosition()
        {
            return transform.position;
        }

        protected override void OnDespawned()
        {
            base.OnDespawned();
            foreach (var slots in _groups)
            {
                slots.Release();
            }

            _groups.Clear();
        }

        // ---------- Host ----------

        protected override void OnHostSpawned()
        {
            foreach (var slots in _groups)
            {
                slots.Group.MakeSlots();
                _clock.Watch(slots.Group);
            }
        }

        protected override void OnHostDespawned()
        {
            foreach (var slots in _groups)
            {
                _clock.Forget(slots.Group);
            }
        }
    }
}
```

The other files of the module, with their path from `Assets/_Project/Scripts`; the files of items are in the table of [Items](Items.md#unity-c-reference-code):

| File | What it holds |
| --- | --- |
| `Inventory/Domain/SlotGroup.cs` | One group of slots: reading it, the room and the refusal for a unit, adding and setting stacks |
| `Inventory/Domain/ArrivalRules.cs` | What a stack is once it has moved to a place: settled if its clock had ended, its clock started or held up by the policy of the place |
| `Inventory/Domain/LooseRules.cs` | What is special about a stack that lies loose: a pile, what bursts on landing, what a thawed block leaves, where a burst throws |
| `Inventory/Data/SlotGroupDefinition.cs` | The type of a slot group asset: slot count, filter, clock policy |
| `Inventory/Data/ItemFilterDefinition.cs` | The filter that is data: by category, state or item ID, or one filter per slot |
| `Inventory/Data/InventorySettings.cs` | The type of the asset `Settings_Inventory` |
| `Inventory/Runtime/InventoryTransfer.cs` | Host: every move, in one order |
| `Inventory/Runtime/InventoryClock.cs` | Host: ends the clocks of what it watches, and tells a burst |
| `Inventory/Runtime/SceneInventory.cs` | Host: the loose stacks of the scene, landing, the ground, throwing |
| `Inventory/Runtime/LooseStack.cs` | One loose stack on the network |
| `Inventory/Runtime/ReplicatedSlots.cs` | Passes the changes of a replicated list on to its slot group |
| `Inventory/Runtime/PlayerInventory.cs` | The two groups of a player, what a target calls on the host, and the owner's three intents |
| `Inventory/Runtime/PlayerInventories.cs` | Every player's inventory by player ID |
| `Inventory/View/LooseStackView.cs` | The look of a loose stack |
| `Inventory/View/ShownUnit.cs` | One unit that is shown at a place, built anew only when it looks different; the views of a loose stack and of the test store use it |
| `Inventory/InventorySessionInstaller.cs` | Registers for the session: the material and inventory settings, the white-block shapes, the presenter of items, the clock, the scene inventory with the prefab of a loose stack, the transfer and the list of player inventories |
| `Inventory/InventoryPlayerInstaller.cs` | Registers in the local player scope: the character's `PlayerInventory` |
| `Inventory/Armotheca.Inventory.asmdef` | The assembly of the module; references Core, PurrNet and VContainer |

---

## Testing Notes

- **The services in EditMode:** `InventoryHost` builds the clock, the transfer and the scene inventory in a container of its own, with the items and settings of the game and a clock the test sets.
- **EditMode (`ItemFilterTests`):** a filter with nothing set takes every item; it takes by category, by the state a material is in now and by item ID under any condition; it takes what any of its lists names; it can differ from slot to slot.
- **EditMode (`SlotGroupTests`):** a slot that is not there holds nothing; the room on equal stacks and in free slots, and only in the slots the filter opens; why a group takes nothing; the first stack another group accepts, and the refusal that came closest; units go onto equal stacks first and then into the first free slot; a full group gives back what it was given; no unit is lost and no stack is over its size.
- **EditMode (`InventoryTransferTests`):** units that join share their time and both parts of a split stack keep the clock; of more units than fit those that fit move; a refused move says why and changes nothing; a move within one group; the first stack that fits gives the units; filling moves everything that is accepted and leaves the rest; two stacks change places, and one of the two slots may be free; new units; a clock starts when a unit arrives and what stays does not start; a clock that was held up starts anew at full length; what has ended is settled before it joins, and what is gone by then does not move; taking powder away that is set off saves it.
- **EditMode (`InventoryClockTests`):** a place holds up the clocks it names and no other; what arrives with a clock that has ended is settled; nothing runs in what is Sealed; a stack changes when its tick is reached and not before, for every outcome; the check runs about ten times a second; a stack that bursts is one burst where it lies; what is no longer watched does not change.
- **EditMode (`SceneInventoryTests`),** without a network, where a loose stack is a plain object: a dropped unit lies on the ground with its clock; what lands joins the nearest equal stack within the joining distance and shares its time, and what does not fit lies beside it; no clock runs in what lies as it was made until it is taken; as many units are picked up as fit, and whoever comes second gets nothing; a frozen block that thaws on the floor leaves nothing; Blasting Powder never lands and is one burst; a burst throws what lies within its reach straight away, but not to where there is no ground.
- **EditMode (`InventorySheetTests`):** `Settings_Inventory`, the slot counts and the filters of the player inventory are those of the balancing sheet, read from the doc, and every clock runs in the player inventory. Skipped where the docs do not lie beside the game.
- **PlayMode (`LooseStackTests`, `StoreTests`):** a host alone, with real key presses: [_Interaction_Module › Testing Notes](../Interaction/_Interaction_Module.md#testing-notes). Besides what the buttons do they show that a clock stands still in the store and starts anew outside it, and that dropped Blasting Powder leaves nothing and throws the stack beside it.
- **PlayMode (`LooseItemsTests`):** every stack of the test content has a line of its own for the comparison of two processes, and a player can stand at the ends of every row; what was taken or has set is laid anew, and Molten Steel that is taken sets in the backpack at its time. **EditMode (`TestLooseLayoutTests`):** no two places lie within the joining distance of each other.
- **The backpack screen and the HUD:** [_UI_Module › Testing Notes](../UI/_UI_Module.md#testing-notes).
- **PlayMode, second process (`TwoPlayerInventoryTests`):** a guest that plays the bot's scenario `take` takes one unit of a loose stack: the host's stack holds one fewer and the guest's backpack, read on the host, holds that unit; when the client's process is killed the guest's inventory is gone and nothing has appeared in the scene. A guest that joins late with the scenario `stacks` writes the same line as the host for every loose stack that is not live and for every filled slot of the host, a stack with a running clock among them, and writes the changed lines when the host takes another unit.
- **Not tested:** two players who take the last unit at the same moment; a stack that a burst threw before a guest joined; the three intents of the backpack from a client; how many loose stacks a scene carries.

---

## Waits for Later Steps

What the module holds in the design of `master` and not here ([Rebuild_Plan](../../Development_Phases/Rebuild_Plan.md#the-order)).

- **Five inventories,** each with its system ([_Inventory_System › Every Inventory](../../GDD/02_Systems/Inventory/_Inventory_System.md#every-inventory)); the next is `StorageInventory`.
- **A filter that keeps to the first material put in:** with Storage. It is an `IItemFilter` that reads what its group holds.
- **A scene inventory for each scene,** and a directory that gives the one a position lies in: with the second scene, in Exploration. With it, the loose stacks of a scene that is discarded.
- **Loose units that go into the backpack of a player who walks over them:** with the first thing that drops such units.
- **Using a unit up** (a job that takes its units, a delivery, a helper that is set): with Processing, the first system that uses one.
- **A group that grows:** a larger backpack that is bought ([M_Inventory_Player › A Larger Backpack](../../GDD/02_Systems/Inventory/M_Inventory_Player.md#a-larger-backpack)), with Progression. `SlotGroup.SlotCount` is fixed when the group is made and the panels of the interface make their slots once, so both have to learn to grow; the replicated list already can.
- **Saving:** which inventories are saved, and as what, with the step that brings saving back.
- **Events for feedback** when a unit has moved or a clock has ended: with Feedback.

---

## Open Technical Questions

- **Mobs without an object.** A horde mob is a plain object on the host and too many to replicate a list each. Its inventory can be a `SlotGroup` over a plain list that never replicates, since nobody sees a mob's loot before it drops.
- **A store's slots.** With stacks a store holds a few slots where it held dozens; whether the whole list after every change is still too much is measured with Storage.
- **Raws in a filter:** a raw has no category of its own, so a filter for raws would list item IDs. A raw mark in `ItemFilterDefinition` may be better; decide with the first inventory that takes raws only.
- **How many loose stacks a scene can hold** before the objects cost too much is not measured. The test content lays about a hundred.
