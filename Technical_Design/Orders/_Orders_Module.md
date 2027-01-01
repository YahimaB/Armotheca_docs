---
id: _Orders_Module
type: module
module: Orders
namespace: Armotheca.Orders
status: Draft
---

# Orders Module

> **Design:** [_Orders_System](../../GDD/02_Systems/Orders/_Orders_System.md) · **Map:** [_Module_Map](../_Module_Map.md) · **Overview:** [Technical Overview](../Technical_Overview.md)

**Contents:** [Scope](#scope) · [Technical Specifications](#technical-specifications) · [Architecture](#architecture--implementation-approaches) · [What a Letter Asks For](#what-a-letter-asks-for) · [What the Team Can Make](#what-the-team-can-make) · [Writing a Letter](#writing-a-letter) · [Letters](#letters) · [Delivery](#delivery) · [The Mailbox](#the-mailbox) · [Networking](#networking) · [Data](#data) · [Events](#events) · [Reference Code](#unity-c-reference-code) · [Testing Notes](#testing-notes) · [Waits for Later Steps](#waits-for-later-steps)

## Scope

| GDD doc | Implemented in |
| --- | --- |
| [M_Letter_Flow](../../GDD/02_Systems/Orders/M_Letter_Flow.md) | [Letters](#letters), [Delivery](#delivery), [Writing a Letter](#writing-a-letter) |
| [M_Commission_Criteria](../../GDD/02_Systems/Orders/M_Commission_Criteria.md) | [What a Letter Asks For](#what-a-letter-asks-for), [What the Team Can Make](#what-the-team-can-make) |
| Clients ([_Client_Roster](../../GDD/03_Entities/NPCs/Clients/_Client_Roster.md): [E_Adventurers_Guild](../../GDD/03_Entities/NPCs/Clients/E_Adventurers_Guild/E_Adventurers_Guild.md), [E_City_Garrison](../../GDD/03_Entities/NPCs/Clients/E_City_Garrison/E_City_Garrison.md), [E_SOS_Dispatch](../../GDD/03_Entities/NPCs/Clients/E_SOS_Dispatch/E_SOS_Dispatch.md), [E_Arcane_Academy](../../GDD/03_Entities/NPCs/Clients/E_Arcane_Academy/E_Arcane_Academy.md), [E_Eccentric_Collectors](../../GDD/03_Entities/NPCs/Clients/E_Eccentric_Collectors/E_Eccentric_Collectors.md)) | [Data](#data) |
| [E_Mailbox_Nexus](../../GDD/03_Entities/Props/Interactive/E_Mailbox_Nexus/E_Mailbox_Nexus.md) | [The Mailbox](#the-mailbox) |
| [UI_Letter_Commission_Board](../../GDD/05_UI/Screens/UI_Letter_Commission_Board.md), [UI_Pinned_Letter](../../GDD/05_UI/Hud/UI_Pinned_Letter.md), [UI_Mailbox_Marker](../../GDD/05_UI/World/UI_Mailbox_Marker.md), [UI_Messages](../../GDD/05_UI/Hud/UI_Messages.md) | The [Events](#events) here; the views in [_UI_Module › Letter Board](../UI/_UI_Module.md#letter-board), [Pinned Letter](../UI/_UI_Module.md#pinned-letter), [Mailbox Marker](../UI/_UI_Module.md#mailbox-marker), [Messages](../UI/_UI_Module.md#messages) |

---

## Technical Specifications

- **Dependencies:** `Armotheca.Orders` references Core, Inventory, Interaction, Crafting, Processing and Progression. It is the highest module of the game's features so far; only the interface knows it.
- **Time:** every deadline is an absolute host tick ([_Core_Module › Host Clock](../Core/_Core_Module.md#the-host-clock)).
- **Randomness:** one `System.Random` of the host for each session, handed to the rules.

---

## Architecture & Implementation Approaches

### Selected: Approach D — A demand is what the weapon must have

**Key statements**
- What a letter asks for is one small value, `WeaponDemand`, with a field for each criterion. A field that is empty asks for nothing.
- `LetterRules.Judge` compares a weapon with it, criterion by criterion in the order of the design, and gives the first that fails.
- A letter (`Letter`) is a value too: who wrote it, the demand, the pieces, the deadline and the pay. It is made once and changes only when a piece arrives.
- What makes a client different is data (`ClientDefinition`), with an ID and no enum: a new client is a row of a table.
- `LetterWriter` makes the next letter from the clients, from what the team can make and from a random source that is handed in. It is plain C# and knows no network.
- `LetterFlow` is what the host does: it lets letters come and go, judges and pays. It works on a plain list and is tested without a network.
- `LetterBoard` replicates that list, tells every peer what became of a letter, and ticks the flow on the host.
- `Mailbox` is only the target in the world: it opens the board for a player and hands on what they send.

**Key decisions**
- A letter asks for at most one thing of each kind, so a list of criteria would only allow what the design does not have.
- What is replicated is as small as what is on the letter, and points at items and modifiers as every unit does.
- The words of a letter are the interface's: a rule gives a reason as a code and never a text.
- The letters are apart from the mailbox because the HUD shows them wherever the player is.

### Rejected

- **Approach A — Archetypes with an enum and fixed code for each:** a new client edits code.
- **Approach B — A subclass per client:** clients differ in data, not in behaviour.
- **Approach C — A list of criteria, each a kind and a number, with an evaluator for each kind** (the build on `master`): it could ask for two weapons at once or for none, every reader had to turn the number back into what it means, and a new kind needed the enum, a factory, an evaluator and a word, where a field needs a comparison and a word.

---

## What a Letter Asks For

Design: [M_Commission_Criteria](../../GDD/02_Systems/Orders/M_Commission_Criteria.md).

- **`WeaponDemand`** has the weapon and the lowest Quality tier, and where the letter names them an Element, a Shape or an Action, and a stock.
- **`LetterRules.Judge(demand, unit, settings)`** gives a `Rejection`, or none for a weapon that fits. What is no weapon is never the right one. It asks Crafting for everything it compares: `WeaponRules.TierOf`, `ModifierRules.Find`, and the parts of the make ([_Crafting_Module](../Crafting/_Crafting_Module.md)).
- **A new criterion** is a field, a comparison in `Judge` at its place in the order, a value of `Rejection` with its text, a chance in `ClientDefinition` that `LetterWriter` draws, and a line in the letter.

---

## What the Team Can Make

Design: [M_Commission_Criteria › Only What the Team Can Make](../../GDD/02_Systems/Orders/M_Commission_Criteria.md#only-what-the-team-can-make).

- **`MakeableUnits`** of Processing works it out from raws, works and modifiers: [_Processing_Module › What Can Be Made](../Processing/_Processing_Module.md#what-can-be-made). It gives every weapon by its two stocks, and every modifier.
- **`LetterWriter` asks `WorkshopStations` for it** with each letter, so what a letter asks for follows what the team has built until then. Letters that lie on the board are never looked at again. Only raws of the tiers the team has reached count, and only what it has researched. A door will change which raws there are.

---

## Writing a Letter

- **`LetterWriter.TryWrite`** draws a client among those whose threshold the reputation reaches and for which one of its weapons can be made, by weight. Then it draws one of the weapons that can be made, tier, Element, Shape or Action, and stock, each by the chances of the client. The stock is one of the two of that weapon, so all that is asked can be met by one weapon.
- **`TryWriteFirst`** is for the first letter of a session: the first client of the catalog, the first of its weapons, and the lifespan of the settings. If that weapon cannot be made, the first letter is one like any other.
- **Nobody writes** when nothing any client wants can be made: it says so, and the flow asks again after the next pause.
- **`PayRules`** has the gold of a letter, where a named modifier counts by its tier in the `ResearchCatalog`, and the bonus for Flawless work ([Orders › Pay](../../GDD/06_Balancing/Orders.md#pay)).

---

## Letters

Design: [M_Letter_Flow](../../GDD/02_Systems/Orders/M_Letter_Flow.md).

- **`LetterBoard.Letters`** is the list on every peer, the oldest first.
- **On the host tick** `LetterFlow.Advance` takes off the letters whose deadline has passed, and asks for the next one when its time has come and there is room.
- **How much room there is** follows from the number of players that have a character (`PlayerInventories.Count`).
- **The time of the next letter** is drawn anew whenever one comes or goes.
- **It stands in the scene** `Workshop` on the object `Team`, and `OrdersSessionInstaller` registers it in the session scope.

---

## Delivery

- **What a player sends** is an intent of Interaction: the target, the slot of the backpack with the unit the player saw there, and the letter as a number whose meaning only the target knows ([_Interaction_Module › Handing Over](../Interaction/_Interaction_Module.md#handing-over)). The host checks the reach and the unit there.
- **`LetterFlow.Answer`** judges the weapon. A letter that is gone by then changes nothing, and neither does what is no weapon.
- **A weapon that fits is used up** in the backpack (`InventoryTransfer.UseUp`), so it goes nowhere. One that is rejected has never left it.
- **The last piece** takes the letter off the board and pays into the `Treasury`.
- **Everything is changed before anything is told.** An outcome says what the team really lost: with less reputation than the penalty it is only what was there.

---

## The Mailbox

- **`Mailbox`** offers one press, `Read`, which is local: the interface opens the board for that player ([_UI_Module › Letter Board](../UI/_UI_Module.md#letter-board)).
- **It is an `IHandOverTarget`,** and hands what it gets to the `LetterFlow`.
- **The prefab** `PF_Shop_Mailbox` is of white blocks and stands once in `Workshop`.

---

## Networking

| Message | From → to | When | Carries |
| --- | --- | --- | --- |
| `LetterBoard.OnOutcome` | Host → all | Something became of a letter | A `LetterOutcome`: what it was, the letter, the reason of a rejection, what was won or lost, and who sent the weapon |

- **Authority:** the host. A client asks with the intent of [Delivery](#delivery) and nothing else.
- **Replicated state:** the letters, as a `SyncList`. A late joiner gets them with the object, with their absolute deadlines, so nobody sends a time that is left.
- **An outcome is an event and no state:** who joins later has not missed anything that counts.
- **A letter points at its client,** as a unit points at its item. On the wire the client is its ID, and `LetterPacker` finds it in the catalog through a static link that `OrdersSessionInstaller` sets. An ID that is not there is read as no client, so that the rest of the message is not lost. Items and modifiers go by their place in the catalog, as units do ([Items › Networking](../Inventory/Items.md#networking)). `LetterPacker` writes all of it by hand, because the packing PurrNet would make goes wrong with types of our other modules: it sends a tier not at all, and a demand by reflection.
- **An outcome can reach a client a moment before the list changes,** so whoever shows one reads the letter in it and not the list.
- **Bandwidth:** the list changes a few times a minute.

---

## Data

| Definition (SO) | Field | Supplied by |
| --- | --- | --- |
| `ClientDefinition` (`Client_<ID>`) | From which reputation, weight, lifespan, pieces, gold, reputation, what is lost | [Orders › Clients](../../GDD/06_Balancing/Orders.md#clients) |
| `ClientDefinition` | Weapons, tiers, the three chances | [Orders › Demands](../../GDD/06_Balancing/Orders.md#demands) |
| `ClientDefinition` | Colour, how many texts it has | The doc of the client ([_Client_Roster](../../GDD/03_Entities/NPCs/Clients/_Client_Roster.md)) |
| `ClientCatalog` (`Catalog_Clients`) | Every client, in the order of the roster | [_Client_Roster](../../GDD/03_Entities/NPCs/Clients/_Client_Roster.md) |
| `OrderSettings` (`Settings_Orders`) | `RunsOutSeconds`: from when on the time of a letter is marked | [Orders › UI Thresholds](../../GDD/06_Balancing/Orders.md#ui-thresholds) |
| `OrderSettings` | How many letters, the pauses, the first lifespan, the multipliers | [Orders › Letter Rules](../../GDD/06_Balancing/Orders.md#letter-rules), [Pay](../../GDD/06_Balancing/Orders.md#pay) |

- **The clients are written by an editor script** (**Armotheca › Build › Clients**, `ClientBuilder`) from `ClientTable`, one row for each: the definitions, the catalog, and the names and texts in `Texts_Clients.txt`, with the keys `client.<ClientId>` and `client.<ClientId>.text.<number>`. A test holds the table to the docs.

Runtime state: the letters on every peer; on the host the number of the last letter and the time the next one comes. `LetterSave` saves all of it as the section `letters` ([_Core_Module › Saving](../Core/_Core_Module.md#saving)): a letter with IDs in place of what it points at, and with the seconds that it has left. With the number of the last one the easy first letter comes once in a workshop.

---

## Events

| Event | Raised when | Consumed by |
| --- | --- | --- |
| `LetterBoard.OnChanged` | The list of the letters is another one, on every peer | The letter board, the pinned letter and the mailbox marker ([_UI_Module](../UI/_UI_Module.md#letter-board)) |
| `LetterBoard.OnOutcome` | A letter has arrived, a piece was taken, a letter was paid, a weapon was rejected, a letter was missed; on every peer | The messages, and the board for the player who sent the weapon |

---

## Unity C# Reference Code

No other module implements or derives from a type of this one, so nothing is listed. The files, with their path from `Assets/_Project/Scripts`:

| File | What it holds |
| --- | --- |
| `Orders/Data/ClientDefinition.cs`, `ClientCatalog.cs` | What a client is, and all of them |
| `Orders/Data/OrderSettings.cs` | The type of the asset `Settings_Orders` |
| `Orders/Domain/WeaponDemand.cs` | What a letter asks for |
| `Orders/Domain/Letter.cs` | A letter |
| `Orders/Domain/LetterRules.cs`, `Rejection.cs` | Whether a weapon fits, and why not |
| `Orders/Domain/PayRules.cs` | What a letter pays |
| `Orders/Domain/LetterWriter.cs` | The next letter |
| `Orders/Runtime/LetterFlow.cs` | Host: how the letters come, are answered and go |
| `Orders/Runtime/LetterSave.cs` | The letters as they are saved, and back |
| `Orders/Runtime/LetterBoard.cs` | The letters of the session on every peer |
| `Orders/Runtime/LetterPacker.cs` | A letter and an outcome on the wire |
| `Orders/Runtime/LetterOutcome.cs`, `LetterOutcomeKind.cs` | What became of a letter |
| `Orders/Runtime/Mailbox.cs` | The target in the world |
| `Orders/OrdersSessionInstaller.cs` | Registers in the session scope: `OrderSettings`, `ClientCatalog`, `LetterFlow`, `LetterSave` and `LetterBoard`; links the catalog to `LetterPacker` |
| `Orders/AssemblyInfo.cs` | Lets the EditMode tests link a catalog to `LetterPacker` |
| `Orders/Armotheca.Orders.asmdef` | The assembly of the module; references Core, Inventory, Interaction, Crafting, Processing, Progression, PurrNet and VContainer |
| `DevTools/LetterLines.cs` | What the test client writes into its log of the letters and the treasury it sees |
| `Editor/Orders/ClientTable.cs`, `ClientRow.cs`, `ClientBuilder.cs` | The table of the clients, one row of it, and what writes the assets from it |

---

## Testing Notes

- **EditMode (`LetterRulesTests`):** every criterion alone, their order, more than was asked, what is no weapon; the pay with each multiplier, and when the bonus is paid.
- **EditMode (`LetterWriterTests`),** with the clients and stations of the game and many seeds: every letter can be met by a weapon the team can make; the threshold of each client; the first letter; nothing to write when nothing can be made.
- **EditMode (`LetterFlowTests`),** without a network: how letters come and go, the room for the team, answers, pieces, pay and penalties.
- **EditMode (`LetterPackerTests`):** a letter, a demand with empty fields and an outcome go through the packer and come back the same, also as the copy that the host hands itself; a letter of an unknown client comes back without one and otherwise the same.
- **EditMode (`OrderSheetTests`):** the clients, their demands and the settings against the sheet, their names and texts against their docs.
- **A letter for a test** is put on the board with `LetterFlow.Add`, which the flow uses for its own letters too. So no test waits for a drawn letter or a real deadline.
- **PlayMode (`LetterTests`):** a host alone, by key press. The mailbox opens the board; a weapon that fits is gone and paid; one that does not stays, with its reason, and costs what the client says; a letter of several pieces; a letter that is missed; the first letter; room for as many letters as the team may have.
- **PlayMode, second process (`TwoPlayerLetterTests`):** a guest who joins late sees the letters; a guest sends a weapon, and both see the same gold and letters.
- **Not tested:** two players who answer one letter at the same moment, over a real network.

---

## Waits for Later Steps

What `master` holds of the module and this branch does not ([Rebuild_Plan](../../Development_Phases/Rebuild_Plan.md#the-order)).

- **What a letter needs, told to the realms** (`IRequiredMaterialsSource`): with Exploration. The demand and the stations say it.
- **Contracts** (`ContractDesk`, `ContractCrate`): with the void rooms.
- **Emergency Tokens and prestige in the pay:** [Orders › Waits](../../GDD/06_Balancing/Orders.md#waits-for-later-steps).
