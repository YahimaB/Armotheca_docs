---
id: _Building_Module
type: module
module: Building
namespace: Armotheca.Building
status: Draft
---

# Building Module

> **Design:** [_Building_System](../../GDD/02_Systems/Building/_Building_System.md) · **Map:** [_Module_Map](../_Module_Map.md) · **Overview:** [Technical Overview](../Technical_Overview.md)

**Contents:** [Scope](#scope) · [Class Diagram](#class-diagram) · [Technical Specifications](#technical-specifications) · [Architecture](#architecture--implementation-approaches) · [The Grid](#the-grid) · [Pieces](#pieces) · [Building](#building) · [Placing](#placing) · [The Preview](#the-preview) · [Neighbours](#neighbours) · [Saving](#saving) · [Data](#data) · [Networking](#networking) · [Events](#events) · [Reference Code](#unity-c-reference-code) · [Testing Notes](#testing-notes) · [Waits for Later Steps](#waits-for-later-steps)

## Scope

| GDD doc | Implemented in |
| --- | --- |
| [M_Station_Building](../../GDD/02_Systems/Building/M_Station_Building.md) | [Building](#building), [The Grid](#the-grid), [Placing](#placing), [Neighbours](#neighbours) |
| [UI_Placement_Preview](../../GDD/05_UI/World/UI_Placement_Preview.md) | [The Preview](#the-preview) |

The menu, the hint and the messages: [_UI_Module › Building Menu](../UI/_UI_Module.md#building-menu).

---

## Class Diagram

A **piece** is a station or a storage as something that stands on the floor.

```mermaid
classDiagram
    direction LR

    class PieceDefinition {
        <<asset, Data>>
        PieceId : string
        NameKey : string
        InfoKey : string
        Prefab : GridPiece
        Footprint : Footprint
        Raws : RawCount[]
        Gold : int
        IsTall : bool
        At(place) Spot
    }
    class PieceCatalog {
        <<asset, Data>>
        Pieces : PieceDefinition[]
        PositionOf(piece) int
        PieceAt(position) PieceDefinition
    }
    class BuildingSettings {
        <<asset, Data>>
        FarthestFromPlayer : float
        TakeDownSeconds : float
        PowderSeconds : float
    }
    class Footprint {
        <<value, Domain>>
        Width : int
        Depth : int
        PlaceBefore(position, forward, turn, gridSize) GridPlace
    }
    class GridPlace {
        <<value, Domain>>
        X : byte
        Z : byte
        Turn : byte
        Rotation : Quaternion
    }
    class Spot {
        <<value, Domain>>
        Footprint : Footprint
        Place : GridPlace
        Cells : RectInt
        Middle : Vector3
        StandCell : Vector2Int
    }
    class BuildGrid {
        <<Domain>>
        Size : Vector2Int
        Check(spot, others, people) PlaceProblem
        DistanceTo(cells, point) float
        AreNeighbours(one, other) bool
    }
    class PriceRules {
        <<static, Domain>>
        CountOf(raw, stocks) int
        HasRaws(piece, stocks) bool
        FindRaws(piece, stocks) List
    }
    class BuildFloor {
        <<networked component, Runtime>>
        Pieces : GridPiece[]
        Grid : BuildGrid
        RefusalOf(spot, moved, from, farthest) BlockedReason
        PositionOf(spot) Vector3
    }
    class GridPiece {
        <<networked component, Runtime>>
        Definition : PieceDefinition
        Number : int
        Place : GridPlace
        Stock : SlotInventory
        Spot : Spot
        Inventories() SlotInventory[]
        Contents() ItemStack[]
    }
    class PieceTarget {
        <<networked component, Runtime>>
        Piece : GridPiece
        GetOptions(playerId, buffer) int
        CompleteHold(optionId, playerId) void
    }
    class BuildingPrices {
        <<session service, Runtime>>
        StocksWith(backpack) SlotInventory[]
        CountOf(raw, backpack) int
        CanPay(piece, backpack) bool
        TryPay(piece, backpack) bool
        GiveBack(piece, backpack) ItemStack[]
    }
    class FloorBuilder {
        <<session service, Runtime>>
        Build(definition, place, backpack, from) BlockedReason
        Move(piece, place, from) BlockedReason
        TakeDown(piece, backpack) void
        Put(definition, place) GridPiece
    }
    class StartingLayout {
        <<networked component, Runtime>>
        Pieces : PlacedPiece[]
    }
    class FloorNeighbours {
        <<networked component, Runtime>>
        OnEndangered : PieceDefinition
    }
    class PlayerBuilder {
        <<networked component, Runtime>>
        RequestBuild(definition, place) void
        RequestMove(piece, place) void
    }
    class PiecePlacer {
        <<local player service, Runtime>>
        State : PlacerState
        Definition : PieceDefinition
        Aim : GridPlace
        Refusal : BlockedReason
        Pointed : GridPiece
        Choose(definition) void
        Rearrange() void
        Stop() void
    }
    class BuildingBudget {
        <<local player service, Runtime>>
        Gold : int
        CountOf(raw) int
        CanPay(piece) bool
    }
    class PlacementView {
        <<component, View>>
    }
    class PlacementBody {
        <<component, View>>
    }
    class PlayerInteractor {
        <<local player service, Interaction>>
        Focus(focus, onLost) void
        EndFocus() void
    }
    class Treasury {
        <<networked component, Progression>>
        TrySpend(gold) bool
    }
    class InventoryTransfer {
        <<session service, Inventory>>
    }
    class SceneInventory {
        <<session service, Inventory>>
        PushOut(from, to) void
    }

    PieceCatalog o-- PieceDefinition : holds many
    PieceDefinition o-- GridPiece : names the prefab
    PieceDefinition *-- Footprint : contains
    BuildFloor *-- BuildGrid : contains
    BuildFloor o-- GridPiece : holds many
    GridPiece *-- GridPlace : contains
    PieceTarget o-- GridPiece : belongs to

    Spot *-- Footprint : contains
    Spot *-- GridPlace : contains
    BuildGrid ..> Spot : uses
    GridPiece ..> BuildFloor : adds itself
    StartingLayout ..> FloorBuilder : uses
    PieceTarget ..> FloorBuilder : has it taken down
    PlayerBuilder ..> FloorBuilder : uses, on the host
    PlayerBuilder ..> PieceCatalog : uses
    FloorBuilder ..> BuildFloor : asks whether it fits
    FloorBuilder ..> BuildingPrices : has it paid and given back
    BuildingPrices ..> BuildFloor : asks for the storages
    BuildingPrices ..> PriceRules : uses
    BuildingPrices ..> Treasury : uses
    BuildingPrices ..> InventoryTransfer : uses
    FloorBuilder ..> SceneInventory : uses
    FloorNeighbours ..> BuildFloor : uses
    PiecePlacer ..> PlayerInteractor : sets its focus
    PiecePlacer ..> PlayerBuilder : asks the host
    PiecePlacer ..> BuildFloor : asks whether it fits
    PiecePlacer ..> BuildingBudget : asks for the price
    BuildingBudget ..> BuildingPrices : asks for this player
    PlacementView ..> PiecePlacer : shows
    PlacementBody ..> PiecePlacer : shows
```

`PlayerInteractor` belongs to [_Interaction_Module](../Interaction/_Interaction_Module.md), `InventoryTransfer` and `SceneInventory` to [_Inventory_Module](../Inventory/_Inventory_Module.md), `Treasury` to [_Progression_Module](../Progression/_Progression_Module.md).

---

## Technical Specifications

- **Cost:** a place is checked when the aim changes and ten times a second while a player places something, on that player's machine; on the host once for each request. One check is a flood fill over all cells of the floor.
- **Nothing ticks for a piece that stands.** The [neighbours](#neighbours) are looked at twice a second, on the host.
- **The size of a floor** is bound by the three bytes of `GridPlace`: at most 255 cells along a side.

---

## Architecture & Implementation Approaches

### Selected: Approach B — A piece beside the thing, moved only when it is set down

**Key statements**
- The module knows pieces, a grid and a price. What a station or a storage does, it does without knowing that it stands on a grid.
- `GridPiece` is a component beside the `Workstation` or the `MaterialStorage`, on the root of the prefab. Its definition says what it costs and covers.
- `BuildGrid` is the rules alone. `BuildFloor` hands it what stands and where the players are; `FloorBuilder` carries out on the host.
- Placing is a state of the local player alone (`PiecePlacer`).
- While they place or rearrange, the three inputs keep their meaning and act on other targets ([_Interaction_Module › Focus](../Interaction/_Interaction_Module.md#focus)).

**Key decisions**
- **Building is a module and a system of its own,** and not a part of Processing: the floor carries storages as well as stations, it is paid with the gold of Progression, and Transport and the void rooms build on it. Processing would know them all.
- **A piece that is moved stays where it is until it is set down.** So nobody carries anything, there is no state to give back when a player leaves, the station goes on working, and moving is one replicated value.
- **Everything goes with a piece because it is the same object.** Nothing is packed or restored.
- **The host and the preview ask the same methods,** `BuildFloor.RefusalOf` for the place and `BuildingPrices.CanPay` for the price, so what the player sees is what the host will say, but for what has changed meanwhile.

### Rejected

- **Approach A — Lifting** (the build on `master`): a piece had a carrier, followed the player and had to go back when they left; it was refused for whatever lay on it, and nobody could use it meanwhile.
- **Approach C — Moving and taking down as options of the station and the storage:** both would know of the grid, and the windows that open with the options button would have come behind a list.
- **Approach D — Everything in Processing:** see the first key decision.

---

## The Grid

Design: [M_Station_Building › The Grid](../../GDD/02_Systems/Building/M_Station_Building.md#the-grid).

- **Points are in cells,** counted from the corner of the floor; only `BuildFloor` knows where that is in the scene.
- **`GridPlace`** is the lowest cell and the quarter turns. A turn of 0 faces +z, as a prefab does.
- **`Footprint`** is how many cells something covers, seen from its front.
- **`Spot`** is a footprint at a place: the cells it covers, its middle, and the cell in front of it. With an even width that is the one to its own right. Whoever asks about something on the grid asks with a spot; stored and sent is the place alone.
- **`BuildGrid.Check`** gives the first `PlaceProblem` that holds, in the order of the design. The others that stand there are handed in, without the one that moves.
- **Whether something is cut off** is a flood fill over the free cells from all that are kept free: the cell in front of everything and every player have to be reached. Two pieces may share the cell in front.
- **The floor of the `Workshop`** is data on the object `Building_Floor`: its size, the cells the assembly bench stands on (solid) and the ring and the lanes (kept free).

---

## Pieces

- **`GridPiece.Place`** is a `SyncVar`, and every peer puts the object there whenever it changes.
- **`GridPiece.Number`** is given by the host as the piece is put down, and no other piece of the session ever has it. Whoever has to name a piece that a late joiner may not have yet names it by this.
- **A piece adds itself to the floor** as it spawns, on every peer, so all of them have the same list without another message.
- **`Stock`** is the inventory of a storage and nothing for a station: what a price can be taken from.
- **`Contents`** is every stack that lies in it, its leftover tray included. It asks the `IInventoryOwner`s of the object ([_Inventory_Module › Inventories](../Inventory/_Inventory_Module.md#inventories)).
- **`PieceTarget`** is on a child of the prefab with a trigger of the size of the piece on the layer `Piece`. The normal search for targets does not look at that layer.
- **The assembly bench** has none of this: it is an object of the scene, and its cells are solid.

---

## Building

Design: [M_Station_Building › Building](../../GDD/02_Systems/Building/M_Station_Building.md#building), [Rearranging](../../GDD/02_Systems/Building/M_Station_Building.md#rearranging).

- **`FloorBuilder`** has all host logic and no RPC, so the EditMode tests use it as it is.
- **`Build`** asks for the place, the raws and the gold, takes them, and then spawns the piece: in this order two players cannot build with the same ore.
- **`BuildingPrices`** is all there is about a price: who pays (`StocksWith`: the backpack, then the storages as they were built), whether it is enough, paying, and giving back. It takes the raws with `InventoryTransfer.UseUp` from the slots that `PriceRules.FindRaws` names. What of the price has no room in the backpack it hands to whoever asked.
- **`Move`** asks for the place and sets it. A player who holds at the piece is let go by the reach check of the hold ([_Interaction_Module › Holds](../Interaction/_Interaction_Module.md#holds)), and a window closes because the target is lost ([_UI_Module › Navigation](../UI/_UI_Module.md#navigation)).
- **`TakeDown`** reads the contents, despawns the piece, puts the helpers among them into the backpack, gives the price back and then lands what is left with `SceneInventory.Land`, spread over the cells that are free now. The helpers come after the despawn: one that leaves a station which still stands could let its imp begin another job.
- **What lies loose where something is set down** is moved to the cell in front (`SceneInventory.PushOut`).
- **`Put`** builds without a price and without asking whether it fits: for the starting layout and for tests.
- **What is not researched** the host refuses first (`BlockedReason.NotResearched`): `PieceDefinition.ResearchId` names what the team has to know, for a station itself and for a storage the first station of its state. The menu asks the same `ResearchTree` ([_Progression_Module › Research](../Progression/_Progression_Module.md#research)). `Put` does not ask.
- **`FloorSave`** has everything built that stands on the floor as a session begins ([Saving](#saving)): in a new workshop what the `StartingLayout` lists, which is data. It is a component of its own beside the floor, because the builder needs the floor.

---

## Placing

- **`PiecePlacer`** has the state: none, rearranging, placing. The interface begins and ends it; it reads the button that turns itself.
- **While rearranging,** the focus is the layer `Piece`. The press at a `PieceTarget` is a local option and begins placing that piece; the hold of the options button takes it down on the host.
- **While placing,** the focus is the placer itself, a target that does not stand in the world. Its options are local, and the refusal of the place is the reason its press is blocked. So the prompt needs nothing new.
- **The aim** is the place whose middle is nearest to a point in front of the character, inside the floor. Something new begins with its front towards the player, a piece with the turn it has.
- **After it is set down** the state goes on at once, without waiting for the host. If the host refuses, `PlayerBuilder` tells this player why.
- **`BuildingBudget`** is `BuildingPrices` for this player, for the placer and the menu. It listens to the backpack, the storages and the treasury and tells of any change with one event. [Lines](../Transport/_Transport_Module.md) move units all the time, so it tells four times a second at most.

---

## The Preview

Design: [UI_Placement_Preview](../../GDD/05_UI/World/UI_Placement_Preview.md).

- **`PF_Placement_Preview`** is made by `BuildingPlayerInstaller` below the local character, so nobody else has one.
- **`PlacementView`** lays itself into the corner of the floor and shows the lines and the plates, each frame while a player builds and not otherwise.
- **`PlacementBody`** copies the meshes of the prefab, without a component that works.

---

## Neighbours

Design: [M_Station_Building › Neighbours](../../GDD/02_Systems/Building/M_Station_Building.md#neighbours).

- **`FloorNeighbours`** looks twice a second on the host at every stack that bursts and lies in a piece, and with the next tick after anything was built, moved or taken down: what is moved away at the last moment is saved. Whether the fire of a neighbour burns says `Workstation.HasLitFire`.
- **It has the `InventoryClock` start the clock of the unit and stop it:** what bursts has no clock of its own, so one that runs was started here. It ends as any other does, and the burst is that of Inventory ([_Inventory_Module › Clocks](../Inventory/_Inventory_Module.md#clocks)).
- **A unit that is taken away** loses the clock by itself when it arrives in the backpack (`ClockRules.Start`).
- **Powder that a player adds** does not lie with powder that is set off, because the two are not equal. It takes another slot, or the target is full until the danger is over.
- **Everybody is told once** when powder in a piece is set off, and not again for more of it while it is in danger. The message is an RPC and no state: a late joiner sees the clock on the unit.

---

## Saving

`FloorSave` is the section `floor` ([_Core_Module › Saving](../Core/_Core_Module.md#saving)).

- **A piece** is saved with the ID of its definition, its place, its number and its parts.
- **Its parts** are every `ISaved` on its prefab: the station, the storage, the leftover tray, the perches. The floor asks each for its text and knows none of them, so Transport saves helpers and lines without Building knowing Transport.
- **Pieces come back** with the first tick (`FloorBuilder.PutBack`), with the number they had, because lines name their target by it. They are not paid, nobody asks whether they fit, and nothing is pushed out. New pieces get numbers after the highest one.
- **They are filled all at once,** when every one is fully spawned: a slot can only be told to others then, and no line and no imp sees half of the floor. Each is filled by itself: one that cannot be read keeps none of the others empty.
- **A piece that the game does not know any more** is left out with what lay in it.

---

## Data

| Definition (SO) | Field | Supplied by |
| --- | --- | --- |
| `PieceDefinition` | `ResearchId` | [M_Research › What a Research Unlocks](../../GDD/02_Systems/Progression/M_Research.md#what-a-research-unlocks), [M_Material_Storage › Where They Come From](../../GDD/02_Systems/Inventory/M_Material_Storage.md#where-they-come-from) |
| `PieceDefinition` | `Raws`, `Gold`, `Footprint`, `IsTall` | [Building › Price and Size](../../GDD/06_Balancing/Building.md#price-and-size) |
| `PieceDefinition` | The text of `InfoKey` | [_Prop_List › Stations](../../GDD/03_Entities/Props/_Prop_List.md#stations), [M_Material_Storage › The Five Storages](../../GDD/02_Systems/Inventory/M_Material_Storage.md#the-five-storages) |
| `BuildFloor` in the scene | `_size`, `_solid`, `_keptFree` | [Building › The Floor](../../GDD/06_Balancing/Building.md#the-floor) |
| `StartingLayout` in the scene | What stands at the start; where is the scene's | [M_Station_Building › The Start](../../GDD/02_Systems/Building/M_Station_Building.md#the-start) |
| `StartingLayout` in the scene | What lies in it | [Progression › The Start](../../GDD/06_Balancing/Progression.md#the-start) |
| `BuildingSettings` (`Settings_Building`) | `FarthestFromPlayer`, `TakeDownSeconds`, `PowderSeconds` | [Building › Handling](../../GDD/06_Balancing/Building.md#handling), [Neighbours](../../GDD/06_Balancing/Building.md#neighbours) |

- **The definitions are written by a script** (`Scripts/Editor/Building/PieceBuilder.cs`, menu **Armotheca › Build › Pieces**) from the table `PieceTable.cs`, with the catalog and the info texts, as the stations are ([_Processing_Module › Data](../Processing/_Processing_Module.md#data)). `BuildingSheetTests` hold them to the docs.
- **A new station or storage that can be built** needs a row in the sheet and in the table, and on its prefab a `GridPiece` and the child `Piece_Target`. The other steps: [_Processing_Module › Adding a Station](../Processing/_Processing_Module.md#adding-a-station).

---

## Networking

- **Authority:** the host. `PlayerBuilder`, on the character, sends what its owner wants to build or move; the host asks everything anew, also how far the player is away, with the tolerance that every reach check has. Taking down has no request of its own: it is a hold ([_Interaction_Module › Holds](../Interaction/_Interaction_Module.md#holds)).
- **Replicated state:** the pieces as spawned objects, and the place of each. A definition goes over the wire as its place in the catalog.
- **Late join:** the pieces spawn with their places.
- **Disconnect:** nothing to give back.
- **The refusal** goes to the one who asked.

---

## Events

| Event | Raised when | Consumed by |
| --- | --- | --- |
| `BuildFloor.OnChanged` | On every peer: something was built, moved or taken down | `BuildingBudget`; `FloorNeighbours` on the host |
| `PiecePlacer.OnChanged` | For the local player: another state, or something else is being placed; not for another place | The hint on the HUD, `PlacementView` |
| `BuildingBudget.OnChanged` | For the local player: what could pay is different, or something was built, moved or taken down | `BuildingDesk`, for the whole building menu |
| `PlayerBuilder.OnRefused` | For the local player: what they set down last does not stand there; carries the reason | The messages |
| `FloorNeighbours.OnEndangered` | On every peer: powder in a piece has been set off; carries what it lies in | The messages |

---

## Unity C# Reference Code

No other module implements or derives from a type of this one, so nothing is listed. The files, with their path from `Assets/_Project/Scripts`:

| File | What it holds |
| --- | --- |
| `Building/Data/PieceDefinition.cs`, `RawCount.cs` | A station or a storage that can be built, and one part of its price |
| `Building/Data/PieceCatalog.cs` | All of them, in the order of the menu |
| `Building/Data/PlacedPiece.cs` | One entry of the starting layout |
| `Building/Data/BuildingSettings.cs` | The type of the asset `Settings_Building` |
| `Building/Domain/GridPlace.cs`, `Footprint.cs`, `Spot.cs` | Where something stands, how large it is, and which cells that are |
| `Building/Domain/BuildGrid.cs`, `PlaceProblem.cs` | Whether something may stand at a place, and why not |
| `Building/Domain/PriceRules.cs` | The raws of a price in the inventories that pay |
| `Building/Domain/PlacerState.cs` | The three states of a player who builds |
| `Building/Runtime/BuildFloor.cs` | The floor: what stands on it, the question whether something may, and the way between cells and the scene |
| `Building/Runtime/GridPiece.cs` | What makes a station or a storage a piece: its place, its contents |
| `Building/Runtime/PieceTarget.cs` | What a player finds of a piece while rearranging |
| `Building/Runtime/BuildingPrices.cs` | Who pays, whether it is enough, paying and giving back |
| `Building/Runtime/FloorBuilder.cs` | Host: builds, moves, takes down |
| `Building/Runtime/StartingLayout.cs` | What stands in a new workshop, and what lies in it |
| `Building/Runtime/FloorSave.cs` | Host: has the floor built as a session begins, and saves it |
| `Building/Runtime/FloorNeighbours.cs` | Host: Blasting Powder beside a fire |
| `Building/Runtime/PlayerBuilder.cs` | What one player asks the host for, and the refusal |
| `Building/Runtime/PiecePlacer.cs` | The local player while they build: the state, the aim, the inputs |
| `Building/Runtime/BuildingBudget.cs` | What the local player could pay with now |
| `Building/View/PlacementView.cs`, `PlacementBody.cs` | The preview: the lines and the plates; the body |
| `Building/BuildingSessionInstaller.cs` | Registers in the session scope: `PieceCatalog`, `BuildingSettings`, `BuildFloor`, `FloorNeighbours`, `BuildingPrices`, `FloorBuilder` |
| `Building/BuildingPlayerInstaller.cs` | Registers in the local player scope: `PlayerBuilder`, `BuildingBudget`, `PiecePlacer`; makes the preview |
| `Building/AssemblyInfo.cs` | Lets the EditMode tests do by hand what a piece does as it spawns |
| `Building/Armotheca.Building.asmdef` | The assembly of the module |
| `Editor/Building/PieceTable.cs`, `PieceRow.cs` | Everything that can be built, as a table |
| `Editor/Building/PieceBuilder.cs` | Writes the definitions, the catalog and the texts from the table |
| `DevTools/Building/PieceSteps.cs`, `PieceLines.cs` | For the tests and the bot: placing and picking up by key press, and what stands on a peer as lines of text |

---

## Testing Notes

- **EditMode (`BuildGridTests`):** turns and the cell in front; each reason against a place; what is moved may overlap its old place; nobody and nothing is walled in; the place found in front of a player.
- **EditMode (`PriceRulesTests`):** which units count, and who pays first.
- **EditMode (`BuildingPricesTests`),** without a network: the order of who pays, a storage that pays the rest, raws and gold both needed, and what comes back.
- **EditMode (`FloorBuilderTests`),** without a network: built only when it is paid; moving for nothing; the price back and what does not fit on the floor; what lay in a piece falls down, and powder bursts; loose units are pushed out in front.
- **EditMode (`FloorNeighboursTests`),** without a network: what is set off beside which fire, what saves it, and who is told.
- **EditMode (`BuildingSheetTests`, `BuildingContentTests`):** the definitions, the floor and the settings against the docs; every piece inside its cells with its target over all of them; the front on the side a player stands; the starting layout by the rules of the grid.
- **PlayMode (`BuildingTests`),** by key press: something new is refused without the price, turned, paid and used; a station is moved with its fire, its job and its units, and put back; one is taken down; powder beside the forge is set off, saved and bursts.
- **PlayMode, second process (`TwoPlayerBuildingTests`):** a guest who joins late sees what stands where, and builds and moves for everybody (the scenario `build`).
- **For other tests** `BuildingSteps.PutAsync` puts a station or a storage on the floor that does not stand at the start.
- **Not tested:** two players who set something down in the same place at the same moment; a real gamepad; a guest who hears of powder beside a fire.

---

## Waits for Later Steps

What `master` holds of building and this branch does not ([Rebuild_Plan](../../Development_Phases/Rebuild_Plan.md#the-order)).

- **Several floors:** the services get the one `BuildFloor` of the session. A void room brings its own, and whoever asks then has to say which. With Exploration.
