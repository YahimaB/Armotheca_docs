---
id: _Transport_Module
type: module
module: Transport
namespace: Armotheca.Transport
status: Draft
---

# Transport Module

> **Design:** [_Transport_System](../../GDD/02_Systems/Transport/_Transport_System.md) · **Map:** [_Module_Map](../_Module_Map.md) · **Overview:** [Technical Overview](../Technical_Overview.md)

**Contents:** [Scope](#scope) · [Class Diagram](#class-diagram) · [Technical Specifications](#technical-specifications) · [Architecture](#architecture--implementation-approaches) · [Seats and Perches](#seats-and-perches) · [Lines](#lines) · [Sending](#sending) · [The Helpers Mode](#the-helpers-mode) · [The View](#the-view) · [Saving](#saving) · [Data](#data) · [Networking](#networking) · [Events](#events) · [Reference Code](#unity-c-reference-code) · [Testing Notes](#testing-notes) · [Waits for Later Steps](#waits-for-later-steps)

## Scope

| GDD doc | Implemented in |
| --- | --- |
| [M_Helpers](../../GDD/02_Systems/Transport/M_Helpers.md) | [The Helpers Mode](#the-helpers-mode), [Seats and Perches](#seats-and-perches); how helpers are made: [_Processing_Module › Works](../Processing/_Processing_Module.md#works) |
| [M_Material_Transport](../../GDD/02_Systems/Transport/M_Material_Transport.md) | [Lines](#lines), [Sending](#sending) |
| [UI_Lines](../../GDD/05_UI/World/UI_Lines.md) | [The View](#the-view) |

What an imp does at its station: [_Processing_Module › Imps](../Processing/_Processing_Module.md#imps). The button, the hint, the words and the messages: [_UI_Module › Building Menu](../UI/_UI_Module.md#building-menu).

---

## Class Diagram

```mermaid
classDiagram
    direction LR

    class TransportSettings {
        <<asset, Data>>
        ProductPerches : int
        TrayPerches : int
        StoragePerches : int
        Tiers : LineTier[]
        TierOf(tier) LineTier
    }
    class LineTier {
        <<Data>>
        UnitsAMinute : float
        IntervalSeconds : float
        Reach : float
        FlightSpeed : float
        Height : float
    }
    class LineCourse {
        <<value, Domain>>
        From : int
        To : int
        Start : Vector2Int
        End : Vector2Int
        Tier : int
        Length : float
        SharesAnEndWith(other) bool
    }
    class LineRules {
        <<static, Domain>>
        Check(line, settings, obstacles, others) LineProblem
        FindProblems(oldestFirst, settings, obstacles) List
    }
    class LineState {
        <<value, Domain>>
        Target : int
        Problem : LineProblem
        Runs : bool
    }
    class CargoRules {
        <<static, Domain>>
        SitsOnPerch(helper) bool
        Carries(helper, unit) bool
    }
    class HelperPerches {
        <<networked component, Runtime>>
        Piece : GridPiece
        Perches : SlotInventory
        Seat : SlotInventory
        Cargo : SlotInventory
        Stream : SlotInventory
        Port : LinePort
        HelperAt(perch) ItemValue
        LineOf(perch) LineState
    }
    class LinePort {
        <<Runtime>>
        Outputs : IReadOnlyList~LineOutput~
        Accepts : SlotInventory[]
        CanEverTake(unit) bool
        KeepsFresh(unit) bool
    }
    class PerchTurns {
        <<Domain>>
        TryFindNext(tick, perch) bool
        MarkSent(perch, readyAt) void
        PassOver(perch, nextLookAt) void
    }
    class LineOutput {
        <<Runtime>>
        Slots : SlotInventory
        FirstPerch : int
        PerchCount : int
        CanGive(unit) bool
    }
    class FloorLines {
        <<session service, Runtime>>
        All : IReadOnlyList~HelperPerches~
        Find(number) HelperPerches
        RefusalOf(from, perch, to) BlockedReason
    }
    class LineOrder {
        <<session service, Runtime>>
        Lay(from, perch, to) BlockedReason
        TakeAway(from, perch) void
        FollowHelper(from, perch) void
        CheckIfStale() void
    }
    class LineMatch {
        <<session service, Runtime>>
        CanSend(helper, output, target) bool
    }
    class LineSender {
        <<networked component, Runtime>>
    }
    class HelperTarget {
        <<networked component, Runtime>>
        Perches : HelperPerches
        GetOptions(playerId, buffer) int
        Interact(optionId, playerId) void
    }
    class HelperOptions {
        <<static, Runtime>>
        Write(backpack, perches, buffer) int
        CarryOut(optionId, transfer, backpack, perches) void
    }
    class HelperTender {
        <<local player service, Runtime>>
        State : TenderState
        Begin() void
        Stop() void
    }
    class LineLayer {
        <<local player service, Runtime>>
        From : HelperPerches
        Perch : int
        Pointed : HelperPerches
        Refusal : BlockedReason
        TakeUp(from, perch) void
    }
    class PlayerLines {
        <<networked component, Runtime>>
        RequestLay(from, perch, to) void
        RequestTakeAway(from, perch) void
    }
    class LinesView {
        <<component, View>>
    }
    class FlightsView {
        <<component, View>>
    }
    class LineLayingView {
        <<component, View>>
    }
    class GridPiece {
        <<networked component, Building>>
        Number : int
    }
    class BuildFloor {
        <<networked component, Building>>
    }
    class PlayerInteractor {
        <<local player service, Interaction>>
        Focus(focus, onLost) void
        EndFocus() void
    }

    TransportSettings *-- LineTier : contains
    HelperPerches o-- GridPiece : belongs to
    HelperPerches *-- LineState : contains one for each perch
    HelperPerches *-- LinePort : contains
    LinePort *-- LineOutput : contains
    LineOutput *-- PerchTurns : contains
    HelperTarget o-- HelperPerches : stands beside

    FloorLines o-- HelperPerches : holds many
    FloorLines ..> LineRules : asks
    FloorLines ..> LineMatch : asks
    FloorLines ..> BuildFloor : asks what stands there
    LineOrder ..> FloorLines : asks whether it is allowed
    LineOrder ..> LineRules : asks which stand still
    LineSender ..> FloorLines : goes through all lines
    LineSender ..> LineOrder : has it look with every tick
    LineSender ..> CargoRules : asks
    HelperTarget ..> HelperOptions : uses
    HelperTender ..> PlayerInteractor : sets its focus
    HelperTender ..> LineLayer : hands over while laying
    LineLayer ..> FloorLines : asks whether it is allowed
    LineLayer ..> PlayerLines : asks the host
    PlayerLines ..> LineOrder : uses, on the host
    LinesView ..> FloorLines : shows
    FlightsView ..> FloorLines : shows
    LineLayingView ..> LineLayer : shows
```

`GridPiece` and `BuildFloor` belong to [_Building_Module](../Building/_Building_Module.md), `PlayerInteractor` to [_Interaction_Module](../Interaction/_Interaction_Module.md).

---

## Technical Specifications

- **Budget:** 0.5 ms a tick on the host for all lines of the floor together. In the Editor a hundred busy lines take 0.04 ms on average, and 0.6 ms in a tick in which all outputs send at once. Spreading them over several ticks would tear gaps into the streams.
- **One loop for the whole floor** (`LineSender`), and no `Update` and no tick for a perch. A perch with nothing to send is looked at five times a second.
- **Traffic:** a unit that is sent changes four slots: at the start, twice in the cargo, and at the target. Each change is one small message to each client ([Network_Architecture §4](../Architectures/Network_Architecture.md#4-replication-primitives)). A line that waits costs nothing. Where a wisp is nobody sends.
- **Exact rules:** ends and corners are counted in half cells, as whole numbers, so that every peer comes to the same answer.

---

## Architecture & Implementation Approaches

### Selected: Approach C — Helpers and cargo as units in inventories of the piece, lines as a target for each perch

**Key statements**
- `HelperPerches`, on a child of every piece, has all that belongs to its helpers: who sits there, where each line leads, and what is under way.
- A line is not an object. It is the number of the target piece beside a perch, and every peer draws it between the two pieces.
- `LineRules` and `CargoRules` are pure. `FloorLines` asks them with what stands on the floor, for the host and for the preview alike.
- Only the host lays and checks lines (`LineOrder`) and sends (`LineSender`).
- A station or a storage knows nothing of lines. `LinePort` is the one place that tells the two apart.

**Key decisions**
- **Transport is a module and a system of its own.** Lines know pieces and the floor, and Building references Processing, so they cannot live in Processing; and Building does without them. What an imp does at its station is Processing's, because it needs nothing of the floor.
- **What sits and what flies are units in inventories,** so moving, taking down, late joining, clocks and the look of a unit are the rules that are there already.
- **A target is named by the number of its piece** (`GridPiece.Number`), which the host gives once and never again. A joiner who has the line before the piece finds the piece as soon as it is there.
- **The one that was changed last stands still,** so the host keeps an order. Everything else about a line every peer could work out for itself; only whether it stands still is replicated.

### Rejected

- **Approach A — Links of the floor as one list** (the build on `master`): a change of one line sent the whole list, and a line had to be found and taken out when a piece went.
- **Approach B — A networked object for each unit in flight:** a spawn and a despawn for each unit, for something that every peer can work out from the moment it leaves.
- **Approach D — One component for the lines in Processing, with a port to the floor:** Processing would have to ask for cells, heights and obstacles without knowing what they are.

---

## Seats and Perches

Design: [M_Material_Transport › Perches](../../GDD/02_Systems/Transport/M_Material_Transport.md#perches), [M_Helpers](../../GDD/02_Systems/Transport/M_Helpers.md).

- **A helper that sits is a unit in an inventory of the piece,** one in each slot. The filter refuses a slot that is filled, because a stack of helpers would fit into it.
- **The seat of an imp** belongs to the station ([_Processing_Module › Imps](../Processing/_Processing_Module.md#imps)), the perches to `HelperPerches`. They come in the order of the outputs: those of the product, then that of the leftover tray.
- **The cargo** is an inventory with a slot for each perch: what the helper there has under way. There are two, because what holds clocks up is an inventory: in `Cargo`, that of the pixies, they run, and `Stream`, that of the nixies, holds them up. A perch sends nothing while anything lies in either.
- **The filter of the cargo** lets go what the helper cannot carry any more, so a frozen block that thaws in the air runs away.
- **Nothing is done for a piece that goes:** helpers and cargo are among its contents, and `FloorBuilder.TakeDown` puts them where they belong ([_Building_Module › Building](../Building/_Building_Module.md#building)).

---

## Lines

Design: [M_Material_Transport › Lines](../../GDD/02_Systems/Transport/M_Material_Transport.md#lines).

- **`LineCourse`** is the way of a line: from the middle of one piece to the middle of another, at the height of a tier.
- **`LineRules.Check`** gives the first problem in this order: too far, something in the way, crosses another. The own two ends are never in the way. A line that only touches a corner or runs exactly along an edge passes, also in the seam between two things. Two lines of one tier cross if they have any point in common, also if they only touch, but never if they share an end.
- **Before that** a line needs a target that is not its own start, and **after it** a target that could take something (`LineMatch`). That one goes through every material and component of the game: what the helper carries, what the output can give in any work of the station, and what the target can take in any of its works, as fuel or by its filter. It is asked when somebody points at another target and when a line is laid.
- **`LineOrder`** keeps the lines with the oldest first. When something was built, moved or taken down it puts those whose ends have moved to the end and has `LineRules.FindProblems` look at all of them: each is checked against those before it that run, so one that stands still is in nobody's way.
- **Changes are looked at together,** with the next tick. A line whose start or target is gone is forgotten there.
- **A line goes with its helper:** the perches tell when somebody else sits there or nobody (`FloorLines.OnHelperChanged`), and the `LineOrder` takes the line away at once, however the helper has left.

---

## Sending

Design: [M_Material_Transport › What Is Sent, and When](../../GDD/02_Systems/Transport/M_Material_Transport.md#what-is-sent-and-when).

- **With every tick** `LineSender` lets the units arrive whose time is up, and then every output send one unit at most.
- **Turns** (`PerchTurns`, one for each output): of the helpers at an output that may send again the one that may for the longest time comes first. One that finds nothing for its target is passed over, keeps its place and is looked at again a moment later.
- **Which unit:** the first stack of the output that the helper carries and the target takes now.
- **Kept room** (`ArrivalPlan`): a copy of what lies in the target, with everything added that is under way to it. Room is asked of the copy, so stack sizes and a storage that keeps to its first item count as they will be. A filter that looks at what lies there sees what really does: the material of a modifier waits until its component has arrived, which it could overtake. It is filled anew for each question and allocates nothing.
- **Into which inventory** a unit goes says `TakerRules`, the rule a player gives by too ([_Inventory_Module › Moving](../Inventory/_Inventory_Module.md#moving)).
- **What fades or sets** (`LinePort.KeepsFresh`): a storage has to hold its clock up. A station is asked whether a job begins at once and by itself with such a unit ([_Processing_Module › Lines](../Processing/_Processing_Module.md#lines)), and only one is under way to it at a time.
- **A flight** (`Flight`) remembers its target and when it arrives. It is the host's alone and ends the same whatever becomes of the line or the helper. What the target does not take is dropped in the free cell in front of it.
- **A wisp arrives** after the length of its line at the flight speed of its tier. **A stream** takes the whole interval of the tier for a unit, however long the line is, and the next unit leaves with the tick in which the last one arrives.
- **One unit leaves an output in a tick.** Where a pixie and a nixie are ready in the same one, the stream can lose that tick.
- **A player can be faster:** the room is kept from other lines only. Then the unit lands in front of the target too.

---

## The Helpers Mode

Design: [M_Helpers › The Helpers Mode](../../GDD/02_Systems/Transport/M_Helpers.md#the-helpers-mode).

- **`HelperTender`** is the mode: a state of the local player alone, which the building menu begins and the building button ends. While tending, the inputs have the targets of the layer `Helper` ([_Interaction_Module › Focus](../Interaction/_Interaction_Module.md#focus)).
- **It ends when the inputs are given anything else to act on,** as the `PiecePlacer` does, so the two never run together and neither knows the other.
- **`HelperTarget`** is what a player finds then, on the child `Helper_Target` of every piece with a trigger of its size. Setting and taking off are options that the host carries out like those of any target. Taking up a line is a local one.
- **`HelperOptions`** writes them from replicated slots and lines only. Each place has an option of its own for taking off, so of two players who do it at once neither gets another helper than the one they saw. All of them together are at most 11 of the 16 that a target may have.
- **While laying,** `LineLayer` itself is the one target of the inputs, as the `PiecePlacer` is while placing. It looks ten times a second for the piece the player stands before, by the measure of every target (`TargetFinder.Score`), and asks `FloorLines` whether the line may go there.
- **`PlayerLines`,** on the character, asks the host with the numbers of both pieces. The host asks everything anew, also how far the player is away, and tells this player why it refuses.

---

## The View

Design: [UI_Lines](../../GDD/05_UI/World/UI_Lines.md).

- **`LinesView`,** one in the scene, draws every line as three thin blocks. It places them anew when a line or the floor has changed.
- **`FlightsView`** beside it shows what is on its way, and is off while nothing is. It keeps one wisp for each perch.
- **`LineMaterials`** has one shared material for each colour, so that many threads are drawn together.
- **A wisp** begins when the peer sees the cargo filled and takes as long as the host says such a flight takes, without a message of its own. It waits at the end until the cargo is empty.
- **A stream** is the thread of its line, thicker and in the colour of the material (`ItemDefinition.FlowColor`, a value of the white-block look). It ends a moment after the cargo is empty, so that it does not flicker between two units.
- **`LineLayingView`,** made below the local character, shows the thread that is being laid and the ring of its reach.
- **How high** a line of each tier is seen is a technical value of `LineTier`; the rules know the tier only. A line begins over the head of its helper and is never seen lower than that, so one of Tier 1 that starts on a high shelf is seen higher than others of its tier.

---

## Saving

The perches of a piece are one part of it ([_Building_Module › Saving](../Building/_Building_Module.md#saving)); `PerchSaver` writes them.

- **Saved are** the helpers on the perches, what is on its way with the time it still needs, and each line with the number of its target and its place in the order of laying, which decides between lines that cross.
- **A line comes back** with the next look of `LineOrder`, when every helper and target is there. It was allowed once, so that is not asked again; without its helper or its target it is left out.
- **A unit that is on its way** goes on from where it was and arrives once.

---

## Data

| Definition (SO) | Field | Supplied by |
| --- | --- | --- |
| `TransportSettings` (`Settings_Transport`) | `ProductPerches`, `TrayPerches`, `StoragePerches` | [Transport › Helpers](../../GDD/06_Balancing/Transport.md#helpers) |
| `LineTier` | `UnitsAMinute`, `Reach`, `FlightSpeed` | [Transport › Lines](../../GDD/06_Balancing/Transport.md#lines) |
| `LineTier` | `Height` | Technical: what is seen |
| `PieceDefinition` of Building | `IsTall` | [Building › Price and Size](../../GDD/06_Balancing/Building.md#price-and-size) |

`TransportSheetTests` hold the asset to the sheet, and the sheet to the promise that a wisp arrives before the next one starts.

---

## Networking

- **Authority:** the host. A player asks for helpers with options of a target and for lines with `PlayerLines`.
- **Replicated state:** of each piece the perches, the cargo and the lines. Flights and turns are the host's alone.
- **Late join:** a joiner gets all of it with the piece. A wisp that flies at that moment starts anew for them.
- **Two players at once:** the first line stands, and the second is checked against it and refused.
- **Disconnect:** nothing to give back: a line that is being laid is known to its player only.

---

## Events

| Event | Raised when | Consumed by |
| --- | --- | --- |
| `FloorLines.OnChanged` | On every peer: a helper has come or gone, or a line is another one | `LinesView`, `FlightsView` |
| `FloorLines.OnHelperChanged` | On every peer: somebody else sits on a perch, or nobody | `LineOrder` on the host |
| `FloorLines.OnCargoChanged` | On every peer: a unit has left or arrived | `FlightsView` |
| `HelperTender.OnChanged` | For the local player: the state is another one | The hint on the HUD, `LineLayingView` |
| `PlayerLines.OnRefused` | For the local player: the line they laid last is not there; carries the reason | The messages |

---

## Unity C# Reference Code

No other module implements or derives from a type of this one, so nothing is listed. The files, with their path from `Assets/_Project/Scripts`:

| File | What it holds |
| --- | --- |
| `Transport/Data/TransportSettings.cs`, `LineTier.cs` | The type of the asset `Settings_Transport`, and what a line of one tier can do |
| `Transport/Domain/LineCourse.cs`, `LineObstacle.cs` | The way of a line over the floor, and what can be in it |
| `Transport/Domain/LineRules.cs`, `LineProblem.cs` | Where a line can go, which of many stand still, and why |
| `Transport/Domain/LineState.cs` | What is replicated of a line |
| `Transport/Domain/CargoRules.cs` | What a pixie and a nixie carry |
| `Transport/Runtime/HelperPerches.cs` | The perches of a piece, their lines and their cargo |
| `Transport/Runtime/LinePort.cs`, `LineOutput.cs` | A station or a storage as what lines start and end at |
| `Transport/Domain/PerchTurns.cs` | Whose turn it is among the helpers that share an output |
| `Transport/Runtime/FloorLines.cs` | All lines of the floor, and whether a new one is allowed |
| `Transport/Runtime/LineMatch.cs` | Whether a target could ever take anything that comes from there |
| `Transport/Runtime/LineOrder.cs` | Host: lays lines, and decides which stand still |
| `Transport/Runtime/LineSender.cs`, `ArrivalPlan.cs`, `Flight.cs` | Host: the one loop that sends, the room that is kept, and a unit on its way |
| `Transport/Runtime/HelperTarget.cs`, `HelperOptions.cs`, `HelperPlace.cs` | What a player finds of a piece in the helpers mode, what can be done there, and a free place for a helper |
| `Transport/Runtime/HelperTender.cs`, `TenderState.cs` | The local player in the helpers mode |
| `Transport/Runtime/LineLayer.cs` | The line the local player has taken up, and where it would go |
| `Transport/Runtime/PlayerLines.cs` | What one player asks the host for, and the refusal |
| `Transport/View/LinesView.cs`, `LineThread.cs`, `LinePath.cs`, `LineMaterials.cs` | The threads of the lines, and their materials |
| `Transport/View/FlightsView.cs`, `Wisp.cs`, `PouredStream.cs` | What is on its way along them |
| `Transport/View/LineLayingView.cs`, `ReachRing.cs` | The line that is being laid, and how far it can go |
| `Transport/TransportSessionInstaller.cs` | Registers in the session scope: `TransportSettings`, `LineSender`, `LineMatch`, `FloorLines`, `LineOrder`, `PerchSaver` |
| `Transport/TransportPlayerInstaller.cs` | Registers in the local player scope: `PlayerLines`, `LineLayer`, `HelperTender`; makes the preview |
| `Transport/AssemblyInfo.cs` | Lets the EditMode tests run the sender tick by tick |
| `Transport/Armotheca.Transport.asmdef` | The assembly of the module |
| `DevTools/Transport/HelperSteps.cs`, `LineLines.cs` | For the tests and the bot: helpers and lines by key press, and what lines a peer sees as text |

---

## Testing Notes

- **EditMode (`LineRulesTests`):** what blocks each height; corners, edges and seams; shared ends; lines on one straight; which of several stand still.
- **EditMode (`CargoRulesTests`):** what each helper carries.
- **EditMode (`PerchTurnsTests`):** who waits longest comes first; one that is passed over waits alone and keeps its place.
- **EditMode (`LineOrderTests`),** without a network: laying, refusals, ends that move, a target that is taken down.
- **EditMode (`LineSenderTests`),** without a network, tick by tick: turns, kept room, what fades, a work that is changed while a unit is on its way, and a measurement of a hundred busy lines.
- **EditMode (`StreamTests`),** the same for nixies: pouring back to back at each tier, what sets slower than it pours, a target that has changed meanwhile.
- **EditMode (`LineLayerTests`, `HelperOptionsTests`):** what a player points at; what is offered with every kind of helper, and that it fits into the list.
- **EditMode (`TransportSheetTests`):** the settings against the sheet.
- **PlayMode (`HelperTests`, `LineTests`):** an imp set by key press; a chain of imps and pixies from ore to a Blade in a Rack; an essence over a Tank to a Core, and Molten Steel into a Casting Bed; a line laid, stopped, put back and taken away by key press; a refusal of the host.
- **PlayMode, second process (`TwoPlayerHelperTests`, `TwoPlayerLineTests`):** a guest who joins late sees the imp, its job, the lines and one that stands still, and lays one.
- **Not tested:** a real gamepad; two players who lay crossing lines at the same moment over the network (the host's rule is tested without one); the traffic of a hundred lines.

---

## Waits for Later Steps

What `master` holds of transport and this branch does not ([Rebuild_Plan](../../Development_Phases/Rebuild_Plan.md#the-order)).

- **Several floors:** the services get the one floor of the session. With the rooms of Exploration each floor has its lines.
