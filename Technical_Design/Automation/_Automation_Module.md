---
id: _Automation_Module
type: module
module: Automation
namespace: Armotheca.Automation
status: Draft
---

# Automation Module

> **Design:** [M_Material_Transport](../../GDD/02_Systems/Processing/M_Material_Transport.md) · [M_Station_Building](../../GDD/02_Systems/Processing/M_Station_Building.md) · **Map:** [_Module_Map](../_Module_Map.md) · **Overview:** [Technical Overview](../Technical_Overview.md)

**Contents:** [Scope](#scope) · [Technical Specifications](#technical-specifications) · [Architecture & Implementation Approaches](#architecture--implementation-approaches) · [Data](#data) · [Networking](#networking) · [Events](#events) · [Floors and Pieces](#floors-and-pieces) · [Building](#building) · [Stops](#stops) · [Imps](#imps) · [Links](#links) · [Neighbours](#neighbours) · [Saving](#saving) · [Unity C# Reference Code](#unity-c-reference-code) · [Testing Notes](#testing-notes) · [Open Technical Questions](#open-technical-questions)

Where things stand on a floor and how a unit gets from one to the next without a player: grid, building, imps, links and what neighbours do to each other. It has no GDD system of its own and serves [Processing](../../GDD/02_Systems/Processing/_Processing_System.md). What a station does with a unit is [_Processing_Module](../Processing/_Processing_Module.md).

## Scope

| GDD doc | Implemented in |
| --- | --- |
| [M_Material_Transport](../../GDD/02_Systems/Processing/M_Material_Transport.md) | Rules 1–5, 19, 20, 22 and 23 in [_Core_Module](../Core/_Core_Module.md#items-and-materials) and [_Interaction_Module › Vessels](../Interaction/_Interaction_Module.md#vessels) (hands, clocks, stores, spilling, burst); rules 15–18 in [_Processing_Module › Fires](../Processing/_Processing_Module.md#fires); [Imps](#imps), [Links](#links), [Neighbours](#neighbours) here |
| [M_Station_Building](../../GDD/02_Systems/Processing/M_Station_Building.md) | [Building](#building), [Floors and Pieces](#floors-and-pieces) |
| [Prototype: Void Factory](../../Development_Phases/Prototype_Void_Factory.md#prototype-rules) (rules of imps and of the grid, until they move into the GDD) | [Imps](#imps), [Floors and Pieces](#floors-and-pieces) |

- [Test_Labs](Test_Labs.md): scenes with fully built chains for each tier, and the combat arena.

---

## Technical Specifications

- **What the build has and this keeps:** `BuildGrid` and `WayFinder` (plain C#, no chance, the same on every peer), `BuildFloor`, `GridPiece`, `PieceHandle`, `PiecePlacer` with its preview, `ImpRoutine` with imps replicated as jobs, `RouteStop`, `FactorySave`.
- **What changes:** pieces are spawned at runtime instead of listed in the scene; a stop is a piece and a port; imps know states; there is a floor in the hall too.
- **What is new:** `StationBuilder`, `FloorLinks`, `FloorNeighbours`, stores as pieces.
- **What goes:** `RuneEngine` ([_Processing_Module › Work Steps](../Processing/_Processing_Module.md#work-steps)).
- **Limits:** 80 pieces, 60 links and 8 imps per floor; a lab floor may hold 60 imps. Floors: the hall and up to four void rooms.
- **Budget:** 0.5 ms per tick on the host for all floors together. An imp costs traffic when its job changes, a link when its film changes, a neighbour check none.

---

## Architecture & Implementation Approaches

### Selected: Approach B — Spawned pieces on a pure grid, links as pairs of stops

**Key statements**
- Everything that stands on a floor is a networked prefab with a `GridPiece`. The host spawns it, gives it a number that never changes, and the floor keeps the list of its pieces by that number.
- **A stop is `StopId`: piece number and port.** Port 0 is the station or store itself, port 1 its leftover tray. Imps, links and the save file name places only this way.
- **A link is not an object.** It is an entry `{kind, from, to}` in a list of the floor. Every peer draws the channel, the hopper or the pipe between the two pieces from that entry.
- `LinkRules` and `NeighbourRules` are pure functions over the grid and over what the pieces hold.
- One loop per floor moves units through links, and one checks neighbours; pieces have no `Update` for either.
- Laying a link and giving an imp its route are the same gesture on the same `RouteStop`: first place, second place.

**Key decisions**
- Links block nobody and have no place on the grid, so an object with cells, collider and handle would be a pretence.
- A pipe must follow when a station is moved; a pair does so by itself, a run of pipe pieces would have to be rebuilt.
- What an imp or a link may take has to be decided in one place, the target's `Accepts`.

### Rejected

- **Approach A — Links as grid pieces, a pipe cell by cell:** more building for the player, hundreds of small networked objects, and a graph search for every unit.
- **Approach C — Conveyor-like items as objects on the way:** a networked transform per unit in flight; the design has only one unit per second and link.

---

## Data

| Definition (SO) | Field | Supplied by |
| --- | --- | --- |
| `AutomationSettings` | imp speed, patience; how many imps come with a room is a field of its `ImpCrew` | [Progression › Void Rooms](../../GDD/06_Balancing/Progression.md#void-rooms), [Prototype › Values](../../Development_Phases/Prototype_Void_Factory.md#values) |
| `LinkDefinition` (three assets) | state, seconds per unit, speed (none: both ends must touch) | [Processing › Transport](../../GDD/06_Balancing/Processing.md#transport) |
| `StoreDefinition` ([_Interaction_Module](../Interaction/_Interaction_Module.md#stores)) | state, capacity | [Processing › Transport](../../GDD/06_Balancing/Processing.md#transport) |
| `StationCatalog` ([_Processing_Module](../Processing/_Processing_Module.md#station-catalog)) | building cost | [Processing › Station Building](../../GDD/06_Balancing/Processing.md#station-building) |

---

## Networking

| State | Owner | Form |
| --- | --- | --- |
| Which pieces exist, their number, place and carrier | Host | Spawned objects; `SyncVar`s on `GridPiece` (three bytes for a place) |
| Links | Host | `SyncList<LinkState>` on `FloorLinks` |
| Imps: job, route, load | Host | `SyncVar<ImpState>` per imp, on change |
| Hired imps | Host | `SyncVar<byte>` on `ImpCrew` |

- **Intents:** `RequestBuild(id, place)`, `RequestTakeDown(piece)`, `RequestLay(kind, from, to)`, `RequestCut(from, to)`, and the existing `RequestPlace` and route options. The host checks each again with the same pure rules the client used for its preview.
- **Order of building:** check, take the materials, spawn. Taking last would allow two players to build with the same ore.
- **Late join:** pieces, links and imps arrive as state. A peer that has a link whose piece has not spawned yet draws it when both are there.
- **Scenes:** a floor's pieces are spawned into the scene of the floor. The hall and the void rooms are public scenes, so everybody sees them.

---

## Events

| Event | Raised when | Consumed by |
| --- | --- | --- |
| `BuildFloor.OnRearranged` (host) | A piece was built, moved or taken down | Imps (new ways), links (check), neighbours, save |
| `StationBuilder.OnBuilt`, `OnTakenDown` | — | Messages, sound |
| `FloorLinks.OnChanged` | A link was laid, cut or fell away; a film changed | Link view, save |
| `ImpCrew.OnChanged` (host) | Hired, or a route has changed | Save |

---

## Floors and Pieces

- **`BuildFloor`** has no serialized list of pieces. Pieces register on spawn (`Add`) and leave on despawn (`Remove`); `Find(number)` finds one, `StopAt(StopId)` one of its places. Its grid, its solid and kept-free areas and its entrance are serialized. It has a `FloorId` (`Hall`, `VoidRoom_01`) and is found through `FloorDirectory`, a session service, by ID or by the position of a player.
- **`GridPiece`** has `SyncVar`s for number, floor and place, and the ID of its station or store. `PieceCarry` beside it knows who carries it: lifting, setting down, preview. Its `Stops` are listed by port: 0 the piece itself, 1 the leftover tray, each with a `RouteStop` of its own.
- **Pieces of the scene** (a void room's contract crate and Assembly Bench) have numbers below 1000 and cannot be taken down, only moved.
- **The hall's Assembly Bench is not a piece.** It stands in the very middle, which with its three cells is no place on the grid; its cells are solid.
- **The hall's floor:** 24 × 20 cells around the middle of the hall. Kept free: the ring of the bench (8 × 8), the lane from the tower to the horn (6 rows) and the lane from the doors to the mailbox (6 columns), so four fields of 9 × 7 cells remain. The generator marks every cell as solid in which something stands: shelves, the merchant, the training dummy. The horn's lane is needed only late, but a team that had built on it would have to clear it.
- **A void room's floor** is the prototype's 20 × 16 cells, with the exit at the south side.
- The first layout of the hall (five stations of Tier I, a Rack) is data of the generator, spawned by the host when the save holds no hall. The generator checks it against the grid.

---

## Building

`StationBuilder`, one per floor, host authority.

1. The menu's Build button calls `BuildPlan.Choose(entry)`, a service of the session that holds only what this machine's player wants. `PlanGhost` shows the `Body` of the prefab.
2. `PiecePlacer` treats the plan like a carried piece: aim, turn, preview, problem. Set down sends `RequestBuild(entryId, place)` and ends the plan; it needs free hands. Drop ends it too.
3. The host checks: the entry is available (`RecipeBook`, or the state's first station for stores), the floor has room (`BuildFloor.Check`), the limits hold, the workshop's `WorkshopStorage` has the materials. Then it takes them (`TryTake`, all or nothing), spawns the prefab with a new number at the place and calls `ReportRearranged`.
4. **Taking down:** while a player carries a lifted piece, the building key sends `RequestTakeDown`. The host returns the materials to the storage. Everything the piece still holds (leftovers, a store's units, the tool) falls down there, raws go to the shelves; then it despawns the piece. The key does not open the menu meanwhile.
5. **Refusals** are codes (`BuildProblem`: `NotOnAFloor`, `NotResearched`, `NoMaterials`, `FloorFull`, `BadPlace`) shown as a message to the asking player only.

---

## Stops

A store can hold units in different conditions and a taker wants one of them, so the taker names the unit. `ItemStopRules` beside it holds the one rule both imps and links follow: `TryTakeFor` (a unit that fades stays where no clock runs until the target has room) and `Deliver` (taken, no room yet, or refused).

```csharp
namespace Armotheca.Interaction
{
    /// <summary>A place where units are fetched and brought without a player's hands.</summary>
    public interface IItemStop
    {
        string DisplayName { get; }
        bool CanBeMoved { get; }     // nothing on it that would fall off

        /// <summary>The state of what it gives when it is set up as it is now; none for a crate, which never gives anything back.</summary>
        MatterState? GivesState { get; }

        /// <summary>The first unit there that the target would accept, or any unit if target is null.</summary>
        bool TryFindFor(IItemStop target, out ItemValue item);

        /// <summary>This kind of unit fits here as it is set up now, even if there is no room at the moment.</summary>
        bool Accepts(in ItemValue item);

        /// <summary>Hands out exactly the unit TryFindFor named. Its clock starts now if it had none.</summary>
        bool TryGive(in ItemValue wanted, out ItemValue item);

        /// <summary>TryReceive would succeed for this unit, with its clock already running.</summary>
        bool CanReceive(in ItemValue item);

        bool TryReceive(in ItemValue item);
    }
}
```

| Stop | Gives | Accepts |
| --- | --- | --- |
| `Workstation` | The product on its output | What the set recipe takes; Charcoal and embers for its hearth |
| `LeftoverTray` (port 1) | Slag, Taint | Nothing |
| `MaterialStore` | The unit whose clock ends first | The kind it holds; anything of its state while empty |
| `AssemblyBench` | The finished weapon | Components for its two sockets |
| `ContractCrate` | Nothing | Weapons its contract wants |

---

## Imps

- **`ImpState`** names source and target by `StopId` and carries `Vessel`, the state the route was given for: the source's `GivesState` at the moment the first place is shown. A store has one state by its kind, so an empty one can be shown too; only a crate cannot be the first place.
- **`ImpRoutine.Fetch`** takes a unit with `TryTakeFor(target, Vessel)` and walks. Everything else about jobs, ways, calling and boredom stays as in the build.
- **Several imps at one place** take turns: `ImpCrew` ticks its imps in the order in which they have waited, the longest first (`ImpRoutine.ByWaiting`). Otherwise the one with the shortest way takes everything.
- **What fades on the way:** the imp is an `IMaterialHolder` ([_Interaction_Module › The Material Clock](../Interaction/_Interaction_Module.md#the-material-clock)); the clock service replaces its load, and `ImpRoutine` publishes the new state. If the target does not accept the load any more, the imp drops it beside the target when it arrives and goes back to fetching. A load that is gone (a wisp) ends the trip.
- **An imp never spills**: spilling is a rule of the player's movement.
- **Numbers:** a crew has as many `Imp` objects in its scene as its room can hold; `Hired` says how many are awake. The first room starts with two, others with one; a finished contract and the merchant call `Hire`.
- **Contracts with several rooms:** there is one contract for the team, however many crates there are. `ContractDesk.OnFinished` names the crate that took the last weapon, and only the crew of that room hires. If that room is full, or the last weapon went through the Outgoing Tube, the first room with a place does. `ImpCrewDirectory` decides, instead of every crew listening for itself.
- **The body** shows the vessel through `IItemPresenter`, like the hands of a player.

---

## Links

`FloorLinks`, one per floor.

| Kind | May be laid when | Moves |
| --- | --- | --- |
| Channel | The two pieces touch; the source gives Molten and the target takes it | One unit per interval, at once |
| Hopper | The two pieces touch; the source gives Powder and the target takes it | One unit per interval, at once |
| Pipe | Both are on the same floor; the source gives Liquid and the target takes it | One unit per interval; it arrives after length ÷ speed |

- **Laying:** choosing a link in the building menu starts a local plan as for a station. The `RouteStop` of every piece then offers "from here" and, after the first, "to here"; the second press sends `RequestLay`. **Showing the same two places again takes the link away** (`RequestCut`), whatever kind was chosen, so there is no entry for cutting. The plan stays until it is dropped or something else is chosen.
- **Moving a unit:** every interval the host asks `from.TryFindFor(to)`, then whether `to` would receive it now, and only then takes it, so a melt stays without a clock in its crucible until the Casting Bed is free. `IItemStop.CanReceive(item)` answers that without changing anything; `TryReceive` uses it too. For a pipe the target is asked when the unit arrives; until then the pipe holds at most as many units as it has intervals of length, and if the target has no room, the last one waits at the end and the pipe backs up.
- **The film:** `LinkState.FilmId` is the substance of the last unit that went in. A unit of another substance is laid `Tainted` as it enters, and the film becomes the new substance.
- **What the target refuses for good** (a tainted unit) leaves the pipe as a `WorldItem` beside the target.
- **Several links from one stop** take turns: the search for the next unit starts behind the link that moved the last one, one unit per tick and floor. A link that could not move asks again after 0.2 s.
- **When a piece is moved or taken down:** channels and hoppers whose ends no longer touch are removed, pipes stay with the moved piece and go with one that is taken down. `GridPiece.CanBeLifted` is false while a pipe at that piece holds a unit.
- **What replicates** is `LinkState`: kind, ends, film, how many units are inside, and a counter of moved units from which every peer sees each one go. The list is sent at most four times a second.
- **The view** draws a pipe along the way an imp would walk between the two standing cells, so round everything, and a channel or a hopper across the middle of the shared edge, from the models `Pipe`, `Channel` and `Hopper`. What is inside has the colour of the film, and a drop runs along with every unit. Only links with a new route are drawn anew.

---

## Neighbours

`FloorNeighbours`, host only, twice a second. Two pieces are neighbours when their footprints share an edge; the list is computed once per layout.

| Between | Rule | Done by |
| --- | --- | --- |
| A piece holding something `Tainted` or a holder, and one holding something `Pure` | A Pure unit without a clock gets one of `NeighbourSeconds` | `WithClock`; `Settle` later takes Pure away |
| A lit fire, and a piece holding something `Volatile` | The same | `Settle` later answers `Burst` |
| The danger has gone | A clock that a neighbour started is cleared | `WithClock(0)` |

- Which clocks a neighbour started follows from the unit: `MaterialRules.CanFade` tells whether it has one of its own, and then it is left alone.
- What a piece holds is asked through `IMaterialHolder`: input tray (not while the station works), output, leftover tray, store. A Bound Tool in its slot and what imps and players carry do not count.
- **`SmokeDrift`** sits on every station that leaves smoke and listens to its `OnFinished`. It offers the unit to each neighbouring station in turn (`TryReceive`); if none takes it, it is gone.

---

## Saving

- `FactorySave` stays the section `factory.<FloorId>`, five seconds after a change of the layout and at the end of a session; there is one for the hall too. What a station is set to and what a store holds change too often for a save of their own and go along with the next one.
- **`FactorySaveData`** per piece: number, definition ID, place, recipe by its asset ID, whether a tool sits on it, jobs in the hearth, and the units of a **store** as stacks. Per link: kind, from, to, film. Per imp: route and vessel. The number of hired imps.
- **Units are saved without clocks.** One whose clock was running is saved as what it becomes, so nobody can stop time by leaving. What lies on stations, on imps and in pipes is not saved, as before.
- **`FloorSetup`** applies a layout, whether it comes from the save or is the first one of the scene, which has the same form: a hall or a lab can start with tools, links, routes and stock.
- On load the host spawns the pieces with their old numbers, and once all have spawned fills them and restores links and imps; what has lost an end is left out. If the layout breaks a rule of the grid, the pieces that fit are placed in their order, a piece of the scene goes to the first place that is free, and the cost of the others goes back to the storage. Until a floor is set up, a save keeps the old section.

---

## Unity C# Reference Code

```csharp
using System;
using System.Collections.Generic;
using UnityEngine;
using Armotheca.Core;
using Armotheca.Interaction;

namespace Armotheca.Automation
{
    /// <summary>A place on a floor, as jobs, links and saves name it.</summary>
    [Serializable]
    public struct StopId : IEquatable<StopId>
    {
        public ushort Piece;    // number of the piece; 0 is none
        public byte Port;       // 0 the piece itself, 1 its leftover tray

        public StopId(ushort piece, byte port = 0) { Piece = piece; Port = port; }

        public readonly bool IsNone => Piece == 0;
        public readonly bool Equals(StopId other) => Piece == other.Piece && Port == other.Port;
    }

    /// <summary>What an imp is doing, as it is replicated: a job, not a position.</summary>
    public struct ImpState
    {
        public ImpPhase Phase;
        public StopId Source;
        public StopId Target;
        public MatterState Vessel;     // the one state it carries on this route
        public ulong Caller;
        public ItemValue Item;
        public Vector3 WalkFrom;
        public Vector3 WalkTo;
        public uint WalkStart;
    }

    // LinkKind and LinkDefinition: Armotheca.Interaction, beside StoreDefinition.

    /// <summary>One link of a floor, as it is replicated and saved.</summary>
    [Serializable]
    public struct LinkState
    {
        public LinkKind Kind;
        public StopId From;
        public StopId To;
        public string FilmId;    // the substance that went through it last
        public byte Load;        // units inside a pipe
        public byte Moved;       // counts what went in
    }

    public enum LinkProblem : byte { None, SamePlace, AlreadyLaid, NotTouching, WrongPlace }

    /// <summary>Whether a link may lie between two stops. Pure; used for the preview and by the host.</summary>
    public static class LinkRules
    {
        public static LinkProblem Check(LinkDefinition link, StopId from, StopId to, IItemStop source, IItemStop target,
                                        bool areTouching, IReadOnlyList<LinkState> laid)
        {
            if (from.Piece == to.Piece) return LinkProblem.SamePlace;
            foreach (LinkState other in laid)
                if (other.From.Equals(from) && other.To.Equals(to)) return LinkProblem.AlreadyLaid;
            if (!link.IsPipe && !areTouching) return LinkProblem.NotTouching;
            if (source.GivesState != link.State) return LinkProblem.WrongPlace;

            // A target that is set to something else now may be set right later; only a unit that is there can prove it wrong.
            return source.TryFindFor(null, out ItemValue sample) && !target.Accepts(sample) ? LinkProblem.WrongPlace : LinkProblem.None;
        }

        /// <summary>A unit enters a pipe. The film of another liquid taints it.</summary>
        public static ItemValue Enter(ref LinkState pipe, in ItemValue unit)
        {
            bool isMixed = !string.IsNullOrEmpty(pipe.FilmId) && pipe.FilmId != unit.ItemId;
            pipe.FilmId = unit.ItemId;
            return isMixed ? MaterialRules.Lay(unit, MaterialConditions.Tainted) : unit;
        }
    }

    /// <summary>What a piece does to the pieces beside it.</summary>
    [Flags]
    public enum NeighbourTraits : byte { None = 0, Spoils = 1, Burns = 2 }

    public static class NeighbourRules
    {
        public static bool Endangers(NeighbourTraits beside, in ItemValue unit) =>
            (unit.Has(MaterialConditions.Pure) && (beside & NeighbourTraits.Spoils) != 0)
            || (unit.Has(MaterialConditions.Volatile) && (beside & NeighbourTraits.Burns) != 0);

        public static bool Spoils(in ItemValue unit, ItemCatalog items) =>
            unit.Category == ItemCategory.Material && (unit.Has(MaterialConditions.Tainted) || items.FormOf(unit).IsHolder);

        /// <summary>The unit with its clock started, cleared or untouched.</summary>
        public static ItemValue Judge(in ItemValue unit, NeighbourTraits beside, uint endsAt, ItemCatalog items)
        {
            if (unit.Category != ItemCategory.Material || MaterialRules.CanFade(unit, items)) return unit;
            if (!Endangers(beside, unit)) return unit.WithClock(0);
            return unit.ClockEndsAt == 0 ? unit.WithClock(endsAt) : unit;
        }
    }
}
```

---

## Testing Notes

- EditMode, pure: `LinkRules` for every problem; `Enter` taints the first unit after a change and no other; `Judge` starts, keeps and clears a clock; a sealed Pure unit is spoiled all the same, a frozen one is not.
- EditMode, a floor without a network (as `FactoryRoom` does today): build, lift and take down give the materials back exactly; numbers survive a save; a link falls away when its end moves off; an imp drops a load its target refuses.
- EditMode, chains: every tier's lab runs from raws to a finished modifier without a player ([Test_Labs](Test_Labs.md)).
- Host and client: a client that joins sees the same pieces, links, films and imps; two clients that build on the same cell get one station and one refusal, and pay once.

## Open Technical Questions

- Players step over links, but do they need a collider for the camera or for footsteps? None is planned.
- The hall's grid was measured on the plan, not in the scene: the generator has to confirm that all 24 × 20 cells lie inside the hexagon.
