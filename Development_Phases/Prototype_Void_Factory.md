# Prototype: Void Factory

> Part of the [Development Roadmap](Development_Roadmap.md) · Design rule: [Vision › Locked Constraints](../GDD/00_Overview/Vision.md#locked-constraints) · Build: [Implementation Status](Implementation_Status.md)

**Focus:** Find out in white blocks whether building a small factory in a void room is fun for 2–4 players, before it enters the design.

**Contents:** [Goal](#goal) · [What Players Do](#what-players-do) · [Prototype Rules](#prototype-rules) · [Values](#values) · [How It Is Built](#how-it-is-built) · [Steps](#steps) · [Playtest Gate](#playtest-gate) · [After the Gate](#after-the-gate) · [Not in the Prototype](#not-in-the-prototype)

This plan owns the rules and values of the prototype until the [gate](#playtest-gate). On "go" they move into the GDD; on "no-go" they are dropped with the branch.

> **Behind the design since 2026-12-27.** The prototype's line makes sword parts at the stations of the cut pipelines. The design now has the stations of the technology tree ([M_Resource_Processing](../GDD/02_Systems/Processing/M_Resource_Processing.md)), a Bound Tool that works a station alone, where this plan has rune engines, rooms without a ceiling ([M_Resource_Processing › Smoke](../GDD/02_Systems/Processing/M_Resource_Processing.md#smoke)), and weapons joined by hand only ([M_Assembly](../GDD/02_Systems/Crafting/M_Assembly.md)). What becomes of the prototype's code is in [_Automation_Module](../Technical_Design/Automation/_Automation_Module.md); its rules for imps and the building grid, and their values, still hold where [M_Material_Transport](../GDD/02_Systems/Processing/M_Material_Transport.md) and [M_Station_Building](../GDD/02_Systems/Processing/M_Station_Building.md) say nothing else.

---

## Goal

A team buys one void room, sets up a line that makes sword parts with imps and rune engines, watches it run through the door from the workshop, and delivers a contract for 12 swords.

The prototype answers four questions:

1. Is planning and improving the line fun, or a chore?
2. Do players still craft by hand when a factory runs?
3. Does everyone still have something to do?
4. Does the see-through door help players follow the factory?

---

## What Players Do

1. Buy the void room at its door in the East Wing.
2. Look through the door: the room is visible from the workshop, live.
3. Bring Iron Ore and Bog Oak from expeditions and put them into the supply hatch beside the door.
4. Enter the room, place the stations and give each imp a route.
5. Join blades and hilts on the room's bench by hand. Imps carry the swords to the contract crate.
6. Finish the contract, get gold and one more imp, and improve the line.

```mermaid
flowchart LR
    HATCH["<b>Supply hatch</b><br/>in the workshop"]
    ORE["Ore shelf"]
    WOOD["Timber shelf"]
    F["Smelting Forge"]
    A["Anvil"]
    Q["Quenching Basin"]
    L["Lathe"]
    C["Carving Bench"]
    B["<b>Assembly Bench</b><br/>a player strikes"]
    CR["<b>Contract crate</b>"]
    HATCH ==> ORE
    HATCH ==> WOOD
    ORE -->|imp| F -->|imp| A -->|imp| Q -->|imp| B
    WOOD -->|imp| L -->|imp| C -->|imp| B
    B -->|imp| CR
```

Eight trips have to be made, and the team starts with fewer imps than that. Players carry the rest themselves, so which trips to automate first is a choice.

---

## Prototype Rules

### Void Room

1. A void room is a place of its own, detached from the workshop like a realm. Its door stands in the East Wing and is bought with gold once the East Wing is open.
2. The room stays open and keeps working while nobody is inside. It has no entry window, no cooldown, no danger and no member list.
3. Any player can enter and leave at any time.

### See-Through Door

1. Before the purchase the door is dark. Once the room is open, its surface is **transparent**: players see the real room, with its stations, imps, items and teammates, and the view shifts as they move.
2. It works both ways: from inside, the door shows the workshop.
3. Looking through is free. Entering is an instant interaction with the same short fade as a Magic Door.

### Rune Engines

1. Every station in the room has a rune engine. It works by itself when an item lies on the station.
2. An engine is slower than a player and needs the same time for an item at every station. Its part gets the baseline Quality of a skipped mini-game.
3. A player can take over a station at any time and play the mini-game for a better part.
4. The Quenching Basin needs no engine: quenching is instant.
5. The Assembly Bench has no engine. A player strikes the mallet.

### Imps

1. An imp has one route: take from one place, bring to another.
2. To give a route, a player calls the imp, then chooses the first and the second place. The imp walks along until it has both.
3. It carries one item at a time and fetches only what its target takes. If the target is occupied, it waits there with the item.
4. Imps stay in their room. They never gather and never fight.
5. An imp with a route that waits too long for something to fetch gets bored: it takes some item in the room and puts it on the floor. Nothing is destroyed, and then it goes back to work. An imp without a route sleeps. This rule can be switched off to compare.

### Building Grid

1. The floor of the room is a grid. Every station, both shelves and the contract crate cover a few cells and can be moved. The door can't.
2. Everything starts in a poor layout: the line works, but its ways are long.
3. A player with empty hands holds the button at the grip on the front corner of an object to lift it, carries it and sets it down. While carrying, the player can turn it in quarter turns or drop it, which puts it back where it was.
4. The carrying player sees the lines of the grid and the cells the object would cover, in the colour for "good" if it fits and for "danger" if not. Both follow the colour vision setting.
5. Every object needs one free cell before its front, where imps stand. A place is refused if it covers such a cell, the entrance or a player, or if somebody or something could not be reached any more.
6. A station can't be lifted while an item lies on it. A shelf keeps its stock.
7. Imps keep their routes and take the shortest way around whatever stands there.

### Contract

1. While the void room is open, one contract at a time is on the board: equal Standard swords, all pieces paid together when the last one arrives. It takes one letter slot.
2. Swords go into the contract crate in the room, without a menu. The Outgoing Tube works too.
3. A contract pays no Flawless bonus. The current rule looks only at the last weapon, so one Flawless sword would raise the pay for all 12.
4. Every finished contract brings one more imp, until every trip has one. The [Void Merchant](../GDD/02_Systems/Progression/M_Void_Merchant.md) sometimes sells one too.
5. A missed contract costs nothing, and the next one arrives soon after.

---

## Values

All values are first guesses.

| Value | Start |
| --- | --- |
| Price of the room | 500 gold |
| Work time of an engine | 12 s per item |
| Imps at the start / at most | 4 / 8 |
| Walking speed of an imp | 2 m/s, because the new ways are shorter than the old aisles |
| Time until an imp is bored | 60 s, longer than a new line needs for its first sword |
| Swords per contract | 12 |
| Time for a contract | 20 min |
| Pause until the next contract | 30 s |
| Pay per sword | 60–75 gold |
| Building grid | 20 × 16 cells of 1 m |
| Cells of the forge and the Assembly Bench | 3 × 2 |
| Cells of everything else | 2 × 1 |
| Distance from which the door shows the room | 32 m, from the middle of the workshop hall |

- **Pay:** about half of what the [City Garrison](../GDD/06_Balancing/Orders.md#client-archetypes) pays per piece, so one contract doesn't pay for a whole workshop tier.
- **Measured speed** (EditMode test in the real room, eight imps, material on the shelves): one sword every 18.3 s in the starting layout and every 12.1 s in a good one. A contract takes 4.5 minutes in the starting layout, plus the supply runs. The longest trip sets the pace, until the engines do.

---

## How It Is Built

### The room: a detached scene

The room is built like a realm ([Realm_Loading](../Technical_Design/Exploration/Realm_Loading.md)): a scene of its own, loaded additively by the host through PurrNet, at a reserved position far from the workshop and the realms. It differs in two points:

| | Realm | Void room |
| --- | --- | --- |
| Who loads it | Only players who entered (private scene) | Every player, also late joiners (public scene) |
| How long it stays loaded | Until the expedition ends | From the purchase to the end of the session |

Both are needed: a player can only see into a room that is loaded on their own machine, and the factory has to go on when nobody is inside. The price is that the room's memory and traffic reach every player, so the room must stay small and quiet on the network.

- **One definition asset per room** names its scene, position, price and tier. A second room must need only a new definition and a new scene, no new code.
- **No new container.** The scene has no scope, so its objects are injected from `SessionScope`, as `Scopes.For` already does.
- **Purchase:** the room definition implements `IDoorOffer`, so buying it, replicating the ownership and saving it work like a Magic Door.
- **Travel:** the existing teleport of `NetworkPlayer`. There is no wait, because the scene is already loaded.

### The see-through door

The room is not behind the door in space, so the door shows a picture from a second camera:

- The window camera stands to the room's door as the player's camera stands to the workshop's door, and cuts off everything in front of the room's door. Its picture is drawn on the door's surface in screen space.
- **Light:** ambient light, fog and the sun apply to the whole game, and only those of the player's own location are on (`LocationAtmosphere`). For the window camera they are swapped to the room's and back within the same frame.
- **Cost:** each player has one window camera, for the nearest visible door within range. Nothing is rendered while no door is in the camera's view; a wall in front of the door is not noticed. It starts at half resolution. A window seen in a window shows a flat glow.
- **Name labels** of objects in the room are hidden in the window.

Magic Doors keep their closed surface: a realm is loaded only for the players inside it, so there is nothing to show to the others.

### Code

| Part | Module | Reuses |
| --- | --- | --- |
| Room definition, loading, door, window, supply hatch | Exploration | `DoorPurchase`, `AbstractBackpackReceiver`, `LocationAtmosphere`, `NetworkPlayer.TeleportTo` |
| Rune engine, imps, routes, building grid, save of the room | Automation (new, layer L3; references Core, Movement, Interaction, Crafting, Progression, Processing, Orders) | `Workstation`, `StationWork`, `AssemblyBench`, `ItemSocket` |
| Ore and timber shelf | Interaction | `StorageShelf` with a `WorkshopStorage` of the room's own |
| Contract and crate | Orders | `Letter`, `OrderManager`; new: `ContractDesk`, `LetterWriter` |

- **Stops:** stations, bench, shelves and crate get one common interface, "give an item" and "accept an item", without a player. In the interaction list, the stop a player shows to an imp goes before everything else in reach.
- **Lathe:** the output is chosen while the lathe is empty, or the engine would start before anyone can choose. The choice stays.
- **Imps are replicated as jobs,** not as moving objects: from, to, item and start tick. Every peer calculates the position, so an imp costs traffic only when its job changes.
- **The grid is plain C#** (`BuildGrid`, `WayFinder`) without chance, so every peer finds the same ways. Only the cell, the turn and the carrier of an object are sent.
- **Setting down:** the carrying player aims on their own machine, so the preview never lags; the host checks the same rules again.
- **New button:** turn, R or the right shoulder button. It can be changed like the others.
- **Generated content:** the scene, the door and the prefabs are added to the greybox generator.

### Saving

The prototype start (`-prototype` in a development build, **Armotheca › Play › Void Factory Prototype** in the Editor) uses its own save folder, starts at Tier 2 and has enough gold for the room, so the real workshop stays untouched. Started normally, the branch uses the real save.

The host's save file keeps the ownership of the room and how it is set up: the place and turn of every object, the chosen output of the lathe, the hired imps, their routes and the stock of the shelves. It is written five seconds after a change and when the session ends. Items on stations and in the hands of imps, and the progress of a contract, are not saved, as in the workshop. If a saved layout breaks a rule of the grid, the room starts with its first layout; a route whose places are gone is left out.

With `-calm-imps`, or **Armotheca › Play › Calm Imps** in the Editor, imps never get bored.

---

## Steps

Work happens on the branch `prototype/void-factory` of `Armotheca_unity`. Every step ends with something that can be played, and meets the roadmap's [Definition of Done](Development_Roadmap.md#networking-first-principle). Rules in plain C# get EditMode tests.

| Step | Theme | Main output |
| --- | --- | --- |
| 1 | Detached room and see-through door | A room that everyone sees through its door, **technical gate** |
| 2 | Rune engines | Stations that work without a player |
| 3 | Imps and routes | A running line, **first look with two players** |
| 4 | Contract | A reason to build the line |
| 5 | Building grid | Players arrange the line themselves |
| 6 | Bored imps and tuning | The version for the playtest |

### State

**2026-12-14:** all six steps are built and committed on the branch, with a building grid in place of pads and with saving. The code was then simplified twice, and the Void Merchant was added. 145 EditMode tests passed then; 66 of them are new. Scripts that press the real keys have played the game since, alone and with a second player; **no person has played it yet**. The EditMode tests were not repeated after the two fixes below.

| Run | What was done |
| --- | --- |
| Alone, in the Editor | Bought the door, looked in from the East Wing and the hall, filled the hatch, entered, moved and turned the anvil, put a lathe back, gave eight routes, got three swords into the crate, left the game and found the room as it was |
| With a second player (development build on the same Mac) | Watched the purchase, looked in, entered, moved the anvil, left and joined late; host and client agreed on every place, hired imp and route each time |
| Void Merchant, alone | Bought ingredients, a part and an imp with mouse and gamepad, at full price and at a discount; tried without gold, with a full crew and after a sell-out; saw new goods arrive; left and found the same goods and time |
| Void Merchant, with a second player | Both pressed Buy for the last piece five times: sold once, paid once, the same on both sides |

The runs found two faults, both fixed: the stall covered the parts on its counter, so nobody could pick them up, and the gamepad lost its selection when the last piece was sold.

| Frame time, development Mac, in the Editor | Median |
| --- | --- |
| In the room with eight working imps | 3.4–5.7 ms |
| At the door, window in view / looking away | 3.6–6.5 ms / 2.8–5.0 ms |

The range comes from the Mac, not from the code: the version before the simplification, measured in the same hour, was as slow as the current one.

Still open:
- How calling imps, building and the preview feel to people, with the mouse and with a gamepad.
- A whole contract of 12 swords, the contract on the letter board and delivery through the tube.
- Two players building at the same moment; a real network; three or four players.
- Traffic with eight imps, frame time on the Steam Deck and with four open realms.
- A second room; sounds, which nobody has listened to.

The two looks of the plan that need people, after step 1 and after step 3, were skipped, so they come first now.

### Step 1: Detached Room and See-Through Door

This is the riskiest part, so it comes first.

**Work:** the `-prototype` start, the room definition, scene and loading, the door with purchase, entering and leaving, and the window in both directions.

**Networking:** the room is a public scene; the ownership of its door replicates like that of a Magic Door.

**Done when:**
- A client in the workshop sees a teammate walk around in the room, live and in the right light, and the view shifts as the client moves.
- A player who joins after the purchase sees the same.
- The workshop looks the same with and without the window in view.
- A player inside a realm is not disturbed when the room is bought.
- A second, empty room works with only a new definition and a new scene.
- The frame time with the window in view is measured on the development Mac and noted here.

**Gate:** if the light can't be swapped cleanly for one camera, rooms get only local lights and share the workshop's ambient light and fog. If the second camera costs too much, lower its resolution and its update rate first. The room stays detached in both cases.

### Step 2: Rune Engines

**Work:** the stations in the room at fixed places, the engine beside `StationWork`, the stop interface, the lathe choice while empty, the supply hatch and the two shelves.

**Networking:** the host runs the engines; the progress replicates through `StationWork`.

**Done when:**
- Iron Ore laid on the forge becomes a hot ingot without a player, and a part made by engines has the baseline Quality.
- A player takes over a running station and makes a better part; a disconnect in the middle leaves the station usable.
- A hatch deposit arrives on the shelves. Anything the room has no shelf for goes to the workshop stock, so nothing is lost.

### Step 3: Imps and Routes

**Work:** four imps, calling and giving a route, walking along the aisles, carrying, waiting.

**Networking:** jobs replicate on change only; traffic with eight imps is measured and noted here.

**Done when:**
- With seven routes set in a test, ore and timber on the shelves become blades and hilts on the bench without a player.
- All peers see the same item in the same imp's hands, also after joining late.
- No item is duplicated or lost when a player and an imp reach for the same one.
- An imp whose player disconnects or goes on an expedition while giving a route goes back to waiting.
- Two people have played it for 20 minutes. If giving routes is tedious, it is changed before step 4.

### Step 4: Contract

**Work:** the contract client, the crate, the extra imp per finished contract.

**Networking:** the contract is a normal replicated letter; the host counts deliveries from the crate and the tube together.

**Done when:**
- 12 Standard swords through the crate complete the contract, pay once and bring an imp.
- The crate refuses a Crude sword and a wand, and the imp leaves such a weapon on the bench and waits there.
- One Flawless sword doesn't change the pay.

### Step 5: Building Grid

First built with twelve fixed pads, then replaced by the grid.

**Work:** objects are lifted, turned and set down on the grid, with a preview; imps find the shortest way around them.

**Networking:** each object replicates its place and its carrier; the host accepts one player per object and checks every place.

**Done when:**
- A team rearranges the running line, and every route keeps working.
- A station can't be lifted while an item lies on it.
- Nothing can be built that cuts off a station, the door or a player.
- A shorter layout makes measurably more parts per minute.

### Step 6: Bored Imps and Tuning

**Work:** the boredom rule with its switch, simple sounds, a first pass over the [values](#values).

**Done when:**
- A team of two completes one contract in 20–30 minutes from the `-prototype` start.
- Frame time with a full room, the window in view and four open realms is measured and noted here.

---

## Playtest Gate

**Sessions:** at least two, with 2 and with 3–4 players, about 60 minutes each. Until Steam is integrated, players connect over a local network or a direct address.

1. 15 minutes of normal play without the room, for comparison.
2. 45 minutes with the room. Half the sessions start with bored imps switched off.

**Go**, if this happens without a hint from the observer:

| Question | Sign |
| --- | --- |
| Is building the line fun? | The team changes or extends a line that already works |
| Do hands still matter? | Players still craft by hand for other letters while the factory runs |
| Does everyone have something to do? | Nobody waits longer than a minute without a task |
| Does the door help? | Players notice a problem through the door and react to it |

**If a sign is missing:**

| Missing | What happens |
| --- | --- |
| Building is fun | **No-go.** The rules are dropped, and Tier 2 gets depth from alchemy alone |
| Hands still matter | Engines become slower or letters ask for more quality, then one more test |
| Something to do | Fewer imps or more hand work at the bench, then one more test |
| The door helps | The room stays, the window camera is removed |

---

## After the Gate

On "go", in this order:

1. The rules move into the GDD as a new system, `Automation`, with its module doc and balancing sheet. The room becomes a location, the imp an entity. This plan then links to them.
2. Stations can be bought, so a second anvil removes a bottleneck.
3. The next parts get their own plan: alloys from an Alchemy Cauldron, fairies, the assembly engine, more and bigger rooms, and the place of factories in the workshop tiers and in the Uber-Weapon.

---

## Not in the Prototype

Alchemy, fairies, wands and staves, an assembly engine, a room with more than one line, linked rooms, walking through the door without a fade, final art, and any change to the economy outside the contract.
