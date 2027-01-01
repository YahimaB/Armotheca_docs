# Rebuild Plan

> Part of the [Development Roadmap](Development_Roadmap.md) · Vision: [Vision](../GDD/00_Overview/Vision.md)

**Focus:** Bring the game and its docs back one system at a time, simple systems first, so that every system that is back has a design doc, a technical doc and code that agree.

**Contents:** [Why](#why) · [The Branches](#the-branches) · [What Was Emptied](#what-was-emptied) · [How a System Comes Back](#how-a-system-comes-back) · [The Order](#the-order) · [Step 1: What Was Left Out](#step-1-what-was-left-out) · [Step 2: What Was Left Out](#step-2-what-was-left-out) · [Step 3: What Was Left Out](#step-3-what-was-left-out) · [Step 4: What Was Left Out](#step-4-what-was-left-out) · [Step 5: What Was Left Out](#step-5-what-was-left-out) · [Step 6: What Was Left Out](#step-6-what-was-left-out) · [Step 7: What Was Left Out](#step-7-what-was-left-out) · [Step 8: What Was Left Out](#step-8-what-was-left-out) · [Step 9: What Was Left Out](#step-9-what-was-left-out) · [Step 10: What Was Left Out](#step-10-what-was-left-out) · [Step 11: What Was Left Out](#step-11-what-was-left-out) · [Step 12: What Was Left Out](#step-12-what-was-left-out) · [Open Points for Later Steps](#open-points-for-later-steps) · [Rules for the Work](#rules-for-the-work)

---

## Why

By 2026-12-30 the design had moved away from the build at its foundation: what an item is, where it is held, and what the interact button does. Almost every module of the build was written against the old foundation, and the docs described a mix of the two. Changing it in place would have meant changing everything at once. On this branch a system is absent until it is right.

## The Branches

| Repository | Branch | What it is |
| --- | --- | --- |
| `Armotheca_docs` | `rebuild` | The docs, with the systems emptied |
| `armotheca_unity` | `rebuild` | The game, with code, tests and generated content emptied |
| Both | `master` | The playable white-block build and all docs as they stood on 2026-12-30. It is the reference and the source every system is brought back from |

`master` stays as it is while the rebuild goes on. Nothing is merged into it until the owner of the game says so.

**Builds of both branches on one machine share the user settings.** A build of this branch that saves the settings writes them without the fields that are not back (music volume, skipping mini-games, colour vision), so a `master` build on the same machine then reads their defaults. Since step 3 this happens whenever a player changes a setting or a button here. The buttons themselves are shared: an action has the same ID on both branches, and a button saved for an action this branch does not have is dropped by the first save here ([_Core_Module › Key Bindings](../Technical_Design/Core/_Core_Module.md#key-bindings)). The tests put the saved settings back as they found them.

## What Was Emptied

**In the docs:**

- `GDD/01_Features`, `GDD/02_Systems`, `GDD/03_Entities`, `GDD/04_Locations`, `GDD/05_UI`, `GDD/06_Balancing`
- `Technical_Design`

**In the game** (`Assets/_Project`):

- `Scripts` and `Tests`: all code, the greybox generator and the development tools included.
- `Data`, `Prefabs` and `Scenes`: content that the generator writes, and prefabs and scenes that need the code.

**Kept:** [Vision](../GDD/00_Overview/Vision.md), [Core_Loop](../GDD/00_Overview/Core_Loop.md), [Glossary](../GDD/00_Overview/Glossary.md) and the rest of `GDD/00_Overview`; `Art_Direction`; `Guidelines`; the docs' skills; in the game the art, audio and character assets, the settings, third-party code, packages and project settings.

Two things follow from what was kept:

- **Links wait.** The kept docs link docs that are not back yet, and sections that a doc came back without. The link check counts such a link as waiting and fails only on a link whose target exists on neither branch.
- **The other docs of this folder describe `master`:** [Implementation_Status](Implementation_Status.md), the [build plan](Build_Plan_Factory_And_Combat.md) and the phase plans. They are rewritten or retired when the systems they speak of are back.

## How a System Comes Back

A system is back when all of this holds. Each point is checked, not assumed.

1. **Its design docs are back and reviewed.** They are taken from `master`, read with the owner of the game, and corrected. The docs of entities, locations and screens that belong to the system come with it, and so does its balancing sheet.
2. **Its terms are in the Glossary** as the docs use them, and the Glossary has nothing left of what the system cut.
3. **Its technical doc is back and matches the design.** The contracts it lists are the built files, not an older shape with a status list, and every other file of the module is named in a table.
4. **Its code is back and matches the technical doc.** A file is taken from `master` together with its `.meta` file, so that prefabs and scenes find it again, and then changed. Code that the design no longer has does not come back.
5. **Its generated content is back:** the part of the generator that writes it, and what it writes.
6. **It compiles, and its tests pass.** The tests are run on this branch.
7. **It can be tried:** a scene exists in which the system can be seen working, with the systems before it.
8. **The link check shows no broken link.** Waiting links are fine.

A system depends only on systems that are back. Where its docs or its code on `master` need a system that comes later, that part stays out until the later system returns, and the doc says what is missing.

## The Order

| Step | System | What comes back | Status |
| --- | --- | --- | --- |
| 1 | Core and Networking | The technical overview, the architecture docs, the Core and Networking modules: scopes, the host clock, session and lobby. No design doc of its own | Back, 2026-12-30. Left out: item types and the ports of later systems in Core, every screen, the greybox generator ([below](#step-1-what-was-left-out)) |
| 2 | Movement | Walk, sprint, jump, roll; the player character; input: the action maps, the input service and its contexts | Back, 2026-12-30. What was left out: [below](#step-2-what-was-left-out) |
| 3 | Interaction | Targeting, the three inputs, prompts, and targets that are used and hold no items: a gate that opens, a screen that opens. With it the UI base and navigation, and the first screens: main menu, lobby, join and settings. Moving items came with step 5 | Back, 2026-12-30. What was left out: [below](#step-3-what-was-left-out) |
| 4 | Items | What an item, a unit and a stack are; material states, containers and conditions; the item list | Back, 2026-12-30. What was left out: [below](#step-4-what-was-left-out) |
| 5 | Inventory | The inventory model, the scene inventory and the player inventory; the presses that take and give. A slot holds a stack ([M_Item › Stacks](../GDD/02_Systems/Inventory/M_Item.md#stacks)), in every inventory | Back, 2026-12-30. What was left out: [below](#step-5-what-was-left-out) |
| 6 | Storage | The five storages and their inventory; since step 7 also the window in which a player picks what to take and give | Back, 2026-12-31. What was left out: [below](#step-6-what-was-left-out) |
| 7 | Stations | What a station does with what lies on it: works, recipes, fires, stands and circles, worked by a player or by itself. Without building and transport | Back, 2026-12-31. What was left out: [below](#step-7-what-was-left-out) |
| 8 | Crafting | Components with a stock and a Quality, made in strikes; the assembly of two into a weapon, and its name; modifiers. With it the three stations a Core needs | Back, 2026-12-31. What was left out: [below](#step-8-what-was-left-out) |
| 9 | Orders | Clients, letters, delivery, and the treasury of the team with gold and reputation: the way from a raw to a weapon to a client can be played | Back, 2026-12-31. What was left out: [below](#step-9-what-was-left-out) |
| 10 | Building | The grid, and placing, moving and taking down stations and storages, for raws and gold; Blasting Powder beside a fire | Back, 2027-01-01. What was left out: [below](#step-10-what-was-left-out) |
| 11 | Transport | Pixies with their wisps, nixies with their streams, imps and the Spirit Stand that makes them | Back, 2027-01-01. What was left out: [below](#step-11-what-was-left-out) |
| 12 | Progression and the Void Merchant | Research that unlocks stations and modifiers, the larger backpack, the merchant who sells raws and changing goods, and saving. The treasury came back with step 9 | Back, 2027-01-01. What was left out: [below](#step-12-what-was-left-out) |
| 13 | Combat | The weapons in the slots, and what a player can be hit by | Not started |
| 14 | Exploration | Realms, nodes, mobs and void rooms. Until then the Void Merchant is where raws come from | Not started |
| 15 | Endgame | The Uber Weapon | Not started |

**The order changed on 2027-01-01,** by the owner's decision: Progression was step 14 and the Void Merchant a part of step 15. With the merchant as the source of raws, research and saving, the workshop is a campaign that can be played without realms.

UI comes back with the system it shows: the prompt with Interaction, the backpack screen with Inventory. The screens of Networking are the exception: they need the UI base, which comes with Interaction, so they return in step 3.

### Step 1: What Was Left Out

Step 1 brought back the [Technical Overview](../Technical_Design/Technical_Overview.md), the [module map](../Technical_Design/_Module_Map.md), the eight [architecture docs](../Technical_Design/Architectures/_Architecture_Map.md), [Core](../Technical_Design/Core/_Core_Module.md) with [Dependency_Injection](../Technical_Design/Core/Dependency_Injection.md), and [Networking](../Technical_Design/Networking/_Networking_Module.md). Each of these docs says what it waits for, in a closing section or in place. In the game the project compiles, a host starts a session and a second process joins it.

What stayed on `master`, and what it waits for. A technical doc says itself what it waits for; this table links it, and holds what no technical doc owns:

| Left out | Waits for |
| --- | --- |
| In Core: ports, helpers, settings fields and texts of systems that are not back. The item types returned with step 4 | [_Core_Module › Waits for Later Steps](../Technical_Design/Core/_Core_Module.md#waits-for-later-steps) |
| In Networking: Steam. Its screens returned with step 3, the catalog hash of the join check with step 4, and what a leaving player's character leaves behind was decided with step 5 | [_Networking_Module › Not Built](../Technical_Design/Networking/_Networking_Module.md#not-built) |
| Containers of later systems; realm, lab and art scenes | [Dependency_Injection › Waits](../Technical_Design/Core/Dependency_Injection.md#waits-for-later-steps), [Application_Architecture › Waits](../Technical_Design/Architectures/Application_Architecture.md#waits-for-later-steps) |
| Rules and sections of the other architecture docs | Said in each doc, in a closing section or in place |
| The greybox generator. `PF_RootScope`, the settings assets, the scenes `Boot`, `MainMenu` and `Workshop` and the installer lists of the scopes are made by hand until it is back | The first step whose content it writes |
| `Armotheca.DevTools`: the game driver, the client bot that plays a scenario in the second process, and the labs | Step 2 brought the driver's key presses and one scenario of the bot; the rest with the systems it drives |
| Tests of absent systems. Kept and adapted: `SessionTests`, `RegistrationTests`, two checks of `ContentTests`, `ContainerTests`, `TwoPlayerTests`. New: `AnchorTests`, `CoreTests`, `HostClockTests`, `LobbyTests`, `JoinHandshakeTests`. | With their systems |

One thing was changed that is not Core or Networking: **the build list** of the project holds the three scenes that exist.

### Step 2: What Was Left Out

Step 2 brought back the design of [Movement](../GDD/02_Systems/Movement/_Movement_System.md) with its four mechanics, [E_Player](../GDD/03_Entities/Player/E_Player/E_Player.md) and the [balancing sheet](../GDD/06_Balancing/Movement.md); the [Movement module](../Technical_Design/Movement/_Movement_Module.md); and in Core the input service with its contexts ([_Core_Module › Input](../Technical_Design/Core/_Core_Module.md#input)). In the game every player of a session gets a character of white blocks in `Workshop`, a camera follows the local one, and it walks, sprints, jumps and rolls with keyboard and mouse and with a gamepad.

What stayed on `master`, and what it waits for. Each doc says itself what it waits for; this table links it, and holds what no doc owns:

| Left out | Waits for |
| --- | --- |
| In the design of movement and of the player | [_Movement_System › Waits](../GDD/02_Systems/Movement/_Movement_System.md#waits-for-later-steps), [M_Roll › Waits](../GDD/02_Systems/Movement/M_Roll.md#waits-for-later-steps), [E_Player › Waits](../GDD/03_Entities/Player/E_Player/E_Player.md#waits-for-later-steps) |
| In Movement | [_Movement_Module › Waits for Later Steps](../Technical_Design/Movement/_Movement_Module.md#waits-for-later-steps) |
| Input actions that nothing reads. Each comes back from `master` with its ID. The interface's context, the key bindings and the actions of interacting returned with step 3 | The system that reads each |
| The greybox generator. `PF_Player`, the camera and the Movement installer on `PF_RootScope`, the spawn points in `Workshop` and the asset `Settings_Movement` were made once by an editor script that is not kept | The first step whose content it writes |
| The rest of `Armotheca.DevTools`: every bot scenario but `move`, the driver's warps and actions, the labs | The systems they drive |

What the build on `master` did differently, each told where it is built:

- **Input** was `GameplayInput` in Movement, which counted open interfaces ([_Core_Module › Input](../Technical_Design/Core/_Core_Module.md#input)).
- **The loop that changes the movement state** sat in a component, and the states and the motor had no test ([_Movement_Module › Architecture](../Technical_Design/Movement/_Movement_Module.md#architecture--implementation-approaches)).
- **The movement state** was a variable the owner wrote ([_Movement_Module › Networking](../Technical_Design/Movement/_Movement_Module.md#networking)).
- **Carrying** slowed a player and blocked the roll. Nothing a player carries touches movement now.

One thing was changed that is not Movement: a build in batch mode is held to 60 frames per second ([_Core_Module › User Settings](../Technical_Design/Core/_Core_Module.md#user-settings)).

### Step 3: What Was Left Out

Step 3 brought back the design of [Interaction](../GDD/02_Systems/Interaction/_Interaction_System.md) with its three mechanics and its [balancing sheet](../GDD/06_Balancing/Interaction.md), the feature doc [F07_Co_Op](../GDD/01_Features/F07_Co_Op.md) with the rules of a session, and the [UI flow](../GDD/05_UI/_UI_Flow.md) with nine `UI_` docs, eight of them new: the screens had none on `master`. On the technical side the [Interaction module](../Technical_Design/Interaction/_Interaction_Module.md), the [UI module](../Technical_Design/UI/_UI_Module.md), and in Core the interface's input context and the [key bindings](../Technical_Design/Core/_Core_Module.md#key-bindings). In the game Play from `Boot` reaches the main menu; a player hosts or joins, gathers in the lobby and starts; in the workshop the prompt names what the target in front of the player offers, a press, a hold and the options button reach it, and the pause screen leads back.

What stayed on `master`, and what it waits for. Each doc says itself what it waits for; this table links it, and holds what no doc owns:

| Left out | Waits for |
| --- | --- |
| In the design of interaction: the game's own targets. The presses and holds that move items returned with step 5, the list of several options with step 7 | [_Interaction_System › Waits](../GDD/02_Systems/Interaction/_Interaction_System.md#waits-for-later-steps), [M_Continuous_Interaction › Waits](../GDD/02_Systems/Interaction/M_Continuous_Interaction.md#waits-for-later-steps) |
| In co-op: hand-offs, revives, expedition membership | [F07_Co_Op › Waits](../GDD/01_Features/F07_Co_Op.md#waits-for-later-steps) |
| Screens and displays of later systems | [_UI_Flow › Waits](../GDD/05_UI/_UI_Flow.md#waits-for-later-steps) |
| In Interaction and UI | [_Interaction_Module › Waits for Later Steps](../Technical_Design/Interaction/_Interaction_Module.md#waits-for-later-steps), [_UI_Module › Waits for Later Steps](../Technical_Design/UI/_UI_Module.md#waits-for-later-steps) |
| The art style of the interface. Every screen is flat panels in the default font | The end of the white-block phase |
| The greybox generator. `Settings_Interaction`, the three test targets with their prefabs and their place in `Workshop`, and what `PF_Player`, `PF_RootScope` and the `Workshop` scene gained were made once by an editor script that is not kept | The first step whose content it writes |
| The rest of `Armotheca.DevTools`: the labs, the arena, the driver's actions for later systems | The systems they drive |

**The interface is written by a kept editor script,** unlike the content above, because every later step adds screens to it: [_UI_Module › The Prefabs](../Technical_Design/UI/_UI_Module.md#the-prefabs).

**The three targets in the workshop are test content** ([_Interaction_Module › Test Targets](../Technical_Design/Interaction/_Interaction_Module.md#test-targets)). They stand in for the game's targets and go when the first real ones can be tried in their place: the gate with the workshop's gates, the crank with the first station that is worked, the board with the mailbox's board.

What the build on `master` did differently, each told where it is built:

- **The options button** did not exist: a target had one press and one hold ([_Interaction_Module › The Three Inputs](../Technical_Design/Interaction/_Interaction_Module.md#the-three-inputs)).
- **The acting player** was the carrier of the hands; a target now gets the player's ID, and since step 5 it asks for that player's inventory by it.
- **Input** was counted requests for the pointer; the interface now pushes a context like everything else ([_UI_Module › Navigation](../Technical_Design/UI/_UI_Module.md#navigation)).
- **Key bindings** were in Movement, and the mouse could not be bound ([_Core_Module › Key Bindings](../Technical_Design/Core/_Core_Module.md#key-bindings)).
- **The prompt** was rebuilt ten times a second and wrote its texts in code ([_UI_Module › Interaction Prompt](../Technical_Design/UI/_UI_Module.md#interaction-prompt)).

Changed besides Interaction and UI:

- **Movement** got the rooted state back ([_Movement_Module › States](../Technical_Design/Movement/_Movement_Module.md#states)).
- **Three decisions of the owner on Movement,** of 2026-12-30, were built with this step: on a gamepad the sprint is the held left shoulder button ([M_Sprint](../GDD/02_Systems/Movement/M_Sprint.md#player-input)); a character that hits a ceiling drops back at once ([M_Jump](../GDD/02_Systems/Movement/M_Jump.md#rules)); and the host does not check a character's movement ([_Movement_Module › Networking](../Technical_Design/Movement/_Movement_Module.md#networking)).
- **The tests of the earlier steps** follow the main menu, which has the input after a session, and every PlayMode test plays with the project's buttons and puts the saved settings back.
- **`Settings_NetworkPrefabs`** lists the two networked test targets.

### Step 4: What Was Left Out

Step 4 brought back what an item is: the hub of the [Inventory system](../GDD/02_Systems/Inventory/_Inventory_System.md) with the two mechanics [M_Item](../GDD/02_Systems/Inventory/M_Item.md) and [M_Item_Conditions](../GDD/02_Systems/Inventory/M_Item_Conditions.md), the [item list](../GDD/03_Entities/Items/_Item_List.md) and the clocks and stack sizes of the [balancing sheet](../GDD/06_Balancing/Inventory.md). On the technical side the topic [Items](../Technical_Design/Inventory/Items.md) under a first page of the [Inventory module](../Technical_Design/Inventory/_Inventory_Module.md), and the catalog hash in the join check ([_Networking_Module › The Session](../Technical_Design/Networking/_Networking_Module.md#the-session)). In the game 86 items have a definition, a unit of any of them is a value with the rules of its state, its container, its conditions and its clock, equal units join to a stack with one clock, and a table in the workshop showed one unit of each and a few units and stacks whose clocks ran, until step 5 laid the same units loose.

What stayed on `master`, and what it waits for. Each doc says itself what it waits for; this table links it, and holds what no doc owns:

| Left out | Waits for |
| --- | --- |
| Where an item can be: inventories, slots, filters, the scene inventory, the player inventory, and with them the clock service and every rule about where a unit is | Returned with step 5 ([below](#step-5-what-was-left-out)) |
| In the item list: the recipes, the tiers, the sources of the raws, the stocks | [_Item_List › Waits](../GDD/03_Entities/Items/_Item_List.md#waits-for-later-steps) |
| The docs of the items that have one. The three weapons and the five components are almost wholly about crafting and fighting, and the catalysts about their guardians and the ritual, so each is a row of the list and a definition now | The weapons and the components with Crafting, the catalysts with Endgame |
| In the code of items: parts, stocks and modifiers, the tier of a helper, what a letter says, the burst clock | [Items › Waits](../Technical_Design/Inventory/Items.md#waits-for-later-steps) |
| How an item looks: colours, icons, a condition that shows. A unit is a white shape | The end of the white-block phase |
| The greybox generator. `Settings_Materials`, `Settings_WhiteBlockShapes`, and in `Workshop` the Inventory installer on the session's scope and the item table were made once by an editor script that is not kept | The first step whose content it writes |

**The item definitions are written by a kept editor script,** as the interface is, because every later step adds items to its table: [Items › Data](../Technical_Design/Inventory/Items.md#data). A test holds the table and the item list of the design together.

**The item table in the workshop was test content,** and it went with step 5: the same units lie loose in the workshop now ([_Inventory_Module › Test Content](../Technical_Design/Inventory/_Inventory_Module.md#test-content)).

What the build on `master` did differently, each told where it is built:

- **Fourteen conditions** were flags on a unit. Four are left ([Items › Material Conditions](../Technical_Design/Inventory/Items.md#material-conditions)). Of the others, Bound was what made a helper and bound smoke, and these are items of their own now; Volatile is a mark on the definition of Blasting Powder; Pure, Tainted, Cursed, Attuned, Blessed, Living, Aged and Spent were what told Moonwater, Taint, Blighted Steel, Hexed Steel, the Attuned Shard, Blessed Steel, the Living Graft, Aged Vitriol and the Spent Shard from another material, and each is a plain material now. With them went the rule that something Pure spoils beside a holder, and three of the four pairs that excluded each other.
- **A lump** was a fifteenth flag; it is a field of the unit.
- **A helper and a catalyst** were made as materials. A unit is made by what its definition is.
- **A slot held one unit.** Items stack, by the owner's decision of 2026-12-30, made after the step and built with it ([M_Item › Stacks](../GDD/02_Systems/Inventory/M_Item.md#stacks), [M_Item_Conditions › The Clock of a Stack](../GDD/02_Systems/Inventory/M_Item_Conditions.md#the-clock-of-a-stack)). What a slot is returned with step 5.
- **Loose smoke** sat in a Jar and thinned out as bound smoke does. By the owner's decision of 2026-12-30 it drifts: no Jar, no shape, no clock ([M_Item › Shaped](../GDD/02_Systems/Inventory/M_Item.md#shaped)).
- **The rules** were in Core; they are in the Inventory module, and what is no material has no state at all, where it counted as a solid.
- **The item assets** were written by the greybox generator from the table of the technology tree, with the names of an older tree: seven of them had no item of the list behind them.

Changed besides Items:

- **The item list has two more items,** by the owner's decision of 2026-12-30: the Ember, the one material in the state Flame, and the Letter.
- **The Rejected Weapon is no item:** it is any finished weapon, so it left the raws of the list and the Glossary's row of the raw until the recipes return.
- **The helpers left the table of the made materials,** where they had a state, for a table of their own.
- **Networking** got the catalog hash in its handshake, with a reason of its own for a denied client.
- **`Assets/ThirdParty/ItemCells` is compiled again.** Step 1 had switched its assembly off until `ItemCategory` returned.
- **Core** loads names that an editor script wrote beside the written texts ([_Core_Module › Texts](../Technical_Design/Core/_Core_Module.md#texts)).
- **The link check** counts a link to a section that a doc came back without as waiting, as it does for a doc that is not back.

### Step 5: What Was Left Out

Step 5 brought back where an item can be: the mechanics [M_Inventory](../GDD/02_Systems/Inventory/M_Inventory.md) and [M_Inventory_Player](../GDD/02_Systems/Inventory/M_Inventory_Player.md) with the rest of the [hub](../GDD/02_Systems/Inventory/_Inventory_System.md), the tables of the player inventory, the scene inventory and the mishaps in the [balancing sheet](../GDD/06_Balancing/Inventory.md), the screens [UI_Backpack](../GDD/05_UI/Screens/UI_Backpack.md), [UI_Weapon_Slots](../GDD/05_UI/Hud/UI_Weapon_Slots.md) and [UI_Hud_Hints](../GDD/05_UI/Hud/UI_Hud_Hints.md), and in the design of Interaction the press that takes and gives and the holds that move units. On the technical side the [Inventory module](../Technical_Design/Inventory/_Inventory_Module.md) has its doc, and Interaction and UI got their parts of it. In the game every unit of the catalog lies loose in the workshop; a player takes one unit with a press and a whole stack with a hold, gives into a test storage and takes out of it, opens the backpack, puts a weapon into its slot and drops what they have; clocks run in the backpack and on the floor, and stand still in the test storage.

What stayed on `master`, and what it waits for. Each doc says itself what it waits for; this table links it, and holds what no doc owns:

| Left out | Waits for |
| --- | --- |
| The inventories of mobs, nodes, stations and helpers. Those of the storages returned with step 6 | [_Inventory_System › Waits](../GDD/02_Systems/Inventory/_Inventory_System.md#waits-for-later-steps), [M_Inventory › Waits](../GDD/02_Systems/Inventory/M_Inventory.md#waits-for-later-steps) |
| In the inventories of a player: what a weapon in a slot does, what a player who bleeds out drops, loose units collected by walking over them, emptying the backpack, buying a larger one | [M_Inventory_Player › Waits](../GDD/02_Systems/Inventory/M_Inventory_Player.md#waits-for-later-steps) |
| A lit fire that sets Blasting Powder off, the stations that hold a clock up, a burst that throws players | [M_Item_Conditions › Waits](../GDD/02_Systems/Inventory/M_Item_Conditions.md#waits-for-later-steps) |
| On the weapon slots of the HUD: modifiers and the time to the next attack. The HUD hint of the building menu returned with step 10 | [UI_Weapon_Slots › Waits](../GDD/05_UI/Hud/UI_Weapon_Slots.md#waits-for-later-steps) |
| In the code of inventories | [_Inventory_Module › Waits for Later Steps](../Technical_Design/Inventory/_Inventory_Module.md#waits-for-later-steps) |
| Saving what an inventory holds | Came back with step 12 |
| The greybox generator. `Settings_Inventory`, the inventory and filter assets, the prefab of a loose stack and the test items with their place in `Workshop`, and what `PF_Player` and the session's scope gained were made once by an editor script that is not kept | The first step whose content it writes |

**The loose units in the workshop are test content** ([_Inventory_Module › Test Content](../Technical_Design/Inventory/_Inventory_Module.md#test-content)). They stand in for what stations make and realms give, and go as those return.

What the build on `master` did differently, each told where it is built:

- **A player carried one item in the hands,** and the backpack took raws only. Nothing is carried in the hands now, and there is no hand-over, no weapon key and no slot for the hands on the backpack screen ([M_Inventory_Player](../GDD/02_Systems/Inventory/M_Inventory_Player.md)).
- **No inventory existed as a type.** Each thing that held items had a class of its own (`PlayerCarrier`, `PlayerBackpack`, `ItemSocket`, `ItemTray`), and each replicated, filtered and moved items by itself. One model and one place that moves serve them all ([_Inventory_Module › Architecture](../Technical_Design/Inventory/_Inventory_Module.md#architecture--implementation-approaches)).
- **The clock service** was in Interaction and watched holders of single units. It is in Inventory and watches stacks.
- **A loose item** was one unit, and its object and its target were one class in Interaction. A loose stack is Inventory's, and its target is a component of Interaction beside it.

The owner's decisions of 2026-12-30 and 2026-12-31 in this step, each told in its doc:

- **One kind of inventory for everything with slots,** of which an owner can have several, in place of seven named ones with groups of slots ([M_Inventory › Inventories](../GDD/02_Systems/Inventory/M_Inventory.md#inventories)).
- **The slot counts** of the backpack and the weapon slots ([Inventory › Player Inventory](../GDD/06_Balancing/Inventory.md#player-inventory)).
- **Blasting Powder in a stack,** and that nothing a player does while moving spills a powder ([M_Item_Conditions › A Burst](../GDD/02_Systems/Inventory/M_Item_Conditions.md#a-burst), [A Pile](../GDD/02_Systems/Inventory/M_Item_Conditions.md#a-pile)).
- **Dropping is done in the backpack,** with a button of its own, and a click selects a slot there ([UI_Backpack](../GDD/05_UI/Screens/UI_Backpack.md#input--navigation)).
- **The backpack can be made larger for gold,** designed here and built with Progression ([M_Inventory_Player › A Larger Backpack](../GDD/02_Systems/Inventory/M_Inventory_Player.md#a-larger-backpack)).
- **What a player who leaves takes with them** ([M_Inventory_Player › Losing Items](../GDD/02_Systems/Inventory/M_Inventory_Player.md#losing-items)). On `master` the host dropped their items first.
- **A hold takes a whole loose stack,** and a unit that lands joins a loose stack close by ([M_Inventory › The Scene Inventory](../GDD/02_Systems/Inventory/M_Inventory.md#the-scene-inventory)).

Changed besides Inventory:

- **Interaction** references Inventory now. An option says what it is about, so the prompt names the item; two reasons were added, `BackpackFull` and `NothingToGive`; and the tap rule has its first target that offers a press and a hold, the loose stack ([_Interaction_Module › Moving Units](../Technical_Design/Interaction/_Interaction_Module.md#moving-units)).
- **Key bindings** have two sets of rows, the buttons of the game and the buttons inside a screen, and an action that follows another one ([_Core_Module › Key Bindings](../Technical_Design/Core/_Core_Module.md#key-bindings)). The screen tells why a button is refused. Three actions joined the asset: `Backpack` came back from `master` with its ID, a second `Backpack` closes the screen from the map `Interface`, and `Drop` has the ID of `master`'s drop key, which was a key of the game there.
- **The test tools:** the game driver has a mouse and a gamepad, and the bot the scenarios `take` and `stacks` in place of `items`.
- **`PF_UI_Settings_Screen`** was written anew by the builder of the interface with other internal IDs and no other content.
- **Movement** says in its doc that pushes wait, and that a burst waits for them.
- **Two asset prefixes** joined [Assets_Naming §5](../Guidelines/Assets_Naming.md#5-data-assets-scriptableobjects): `Inventory_` and `Filter_`.
- **`Armotheca_unity/CLAUDE.md`** has the rules of inventories, of a pooled networked object and of a scene that is open and changed, and the owner's rule of 2026-12-30 on tests: they run at the end of a major step, and between pieces of work the code is only compiled.

### Step 6: What Was Left Out

Step 6 brought back the storages: the mechanic [M_Material_Storage](../GDD/02_Systems/Inventory/M_Material_Storage.md) and the table [Storage](../GDD/06_Balancing/Inventory.md#storage) of the balancing sheet; on the technical side [_Interaction_Module › Storages](../Technical_Design/Interaction/_Interaction_Module.md#storages), and in [_Inventory_Module](../Technical_Design/Inventory/_Inventory_Module.md#inventories) an inventory that keeps to its first material. In the game a Raw Shelf, a Rack, a Lidded Pot, a Bin and a Tank of white blocks stand in the workshop: a press takes a unit or gives one, a hold fills the storage, and what lies in a storage is seen on it.

What stayed on `master`, and what it waits for. Each doc says itself what it waits for; this table links it, and holds what no doc owns:

| Left out | Waits for |
| --- | --- |
| Building, moving and taking down a storage, where storages come from, the helpers and lines at a storage, saving | All came back with steps 10 to 12. The shelves of the hall did not: nothing needs them |
| In the code of storages | [_Interaction_Module › Waits](../Technical_Design/Interaction/_Interaction_Module.md#waits-for-later-steps) |
| The greybox generator. The inventory and filter assets of the storages, their prefabs and their place in `Workshop` were made once by an editor script that is not kept | The first step whose content it writes |

What the build on `master` did differently, each told where it is built:

- **A storage held units,** one in a slot, and kept the kind it held as a replicated value beside them. Its slots hold stacks now, and what it keeps to is read from them ([_Inventory_Module › Inventories](../Technical_Design/Inventory/_Inventory_Module.md#inventories)).
- **A press put in or took out** by what the player had in the hands, and nothing filled a storage or took a stack.

The owner's decisions of 2026-12-31 in this step, each told in its doc:

- **The options button takes a whole stack.** Changed the same day, after step 7: it opens a window with the storage beside the backpack, at all five storages ([M_Material_Storage › The Window](../GDD/02_Systems/Inventory/M_Material_Storage.md#the-window)). `master` has no such window.
- **The size of the storages in stacks** ([Inventory › Storage](../GDD/06_Balancing/Inventory.md#storage)).
- **The Raw Shelf mixes raws,** and a line that starts at it takes what its target needs ([M_Material_Storage › Keeping to One Material](../GDD/02_Systems/Inventory/M_Material_Storage.md#keeping-to-one-material)).
- **A frozen block that thaws in a Rack is lost** ([M_Material_Storage › Clocks in a Storage](../GDD/02_Systems/Inventory/M_Material_Storage.md#clocks-in-a-storage)).
- **The doc of the storages stands with Inventory,** where `master` had it in Processing.

Changed besides Storage:

- **Interaction** has a reason for a target that is full, and one set of option IDs for every target that moves units ([_Interaction_Module › Moving Units](../Technical_Design/Interaction/_Interaction_Module.md#moving-units)).
- **An item filter** can name every raw ([_Inventory_Module › Inventories](../Technical_Design/Inventory/_Inventory_Module.md#inventories)).
- **The test storage is gone,** with its code, prefab, assets and texts.

### Step 7: What Was Left Out

Step 7 brought back what a station does: the hub [_Processing_System](../GDD/02_Systems/Processing/_Processing_System.md) with [M_Material_Processing](../GDD/02_Systems/Processing/M_Material_Processing.md), the stations in [_Prop_List](../GDD/03_Entities/Props/_Prop_List.md), the recipes in [_Item_List](../GDD/03_Entities/Items/_Item_List.md#made-materials), the [balancing sheet](../GDD/06_Balancing/Processing.md), and two interfaces, [UI_Options](../GDD/05_UI/Screens/UI_Options.md) and [UI_Station_Marker](../GDD/05_UI/World/UI_Station_Marker.md). On the technical side the [Processing module](../Technical_Design/Processing/_Processing_Module.md) is back, and Interaction, Inventory and UI got their parts of it. In the game nine stations of white blocks stand in the workshop: Cinder Kiln, Emberheart Forge, Ember Stand, Rune Anvil, Carving Spindle, Mingling Crucible, Casting Bed, Grinding Maw and Transmutation Circle. Iron Ore becomes Forged Heads and Cast Steel, Slag becomes Flux, and Flux goes into Star-steel.

What stayed on `master`, and what it waits for. Each doc says itself what it waits for; this table links it, and holds what no doc owns:

| Left out | Waits for |
| --- | --- |
| The other 23 stations, components, building, neighbours, helpers, research, saving | [M_Material_Processing › Waits](../GDD/02_Systems/Processing/M_Material_Processing.md#waits-for-later-steps) |
| The mechanics of the mini-games, of building and of transport | Came back with steps 8, 10 and 11 |
| The roster of every other prop, and the tiers of the stations | [_Prop_List › Waits](../GDD/03_Entities/Props/_Prop_List.md#waits-for-later-steps) |
| In the code of stations, and the doc `Tech_Tree_Data` | [_Processing_Module › Waits](../Technical_Design/Processing/_Processing_Module.md#waits-for-later-steps) |
| The greybox generator. The prefabs of the stations, their place in `Workshop` and the settings asset were made once by an editor script that is not kept; the station definitions are written by one that is | The first step whose content it writes |

What the build on `master` did differently, each told where it is built:

- **A station was nine classes** that passed one state around. It is one component with its fire as a module ([_Processing_Module › Architecture](../Technical_Design/Processing/_Processing_Module.md#architecture--implementation-approaches)).
- **A running job held its units** in the input. They are used up as it begins.
- **Every recipe was an asset,** and softening a lump a rule of its own. A recipe is a row of its station, and softening is one of them.

The owner's decisions of 2026-12-31 in this step, each told in its doc:

- **Nine stations come first.**
- **One stack of each** ingredient, product, leftover and of Charcoal, and a station works on until the product stack is full ([What a Station Holds](../GDD/02_Systems/Processing/M_Material_Processing.md#what-a-station-holds), [Product](../GDD/02_Systems/Processing/M_Material_Processing.md#product)).
- **One list for several options,** the same at every target ([M_Targeting › Several Options](../GDD/02_Systems/Interaction/M_Targeting.md#several-options)). It takes the place of the screen `UI_Station_Output` of `master`.
- **Loading** is the hold of a station that works alone, and an option at every other ([Using a Station](../GDD/02_Systems/Processing/M_Material_Processing.md#using-a-station)).
- **A stand that lays a fading condition refuses a material that has one** ([M_Item_Conditions › One Fading Condition](../GDD/02_Systems/Inventory/M_Item_Conditions.md#one-fading-condition)).
- **All weapon components come with step 8.** The Rune Anvil and the Carving Spindle make materials only until then.

Changed besides Processing:

- **Inventory:** what an inventory no longer takes after a clock has ended leaves it, which is the general rule behind the thawed block of step 6 ([M_Item_Conditions › What Leaves Its Place](../GDD/02_Systems/Inventory/M_Item_Conditions.md#what-leaves-its-place)); units can be used up; an inventory can be opened without an asset.
- **Interaction:** a target can accept into several inventories, and a storage can only give ([_Interaction_Module › Moving Units](../Technical_Design/Interaction/_Interaction_Module.md#moving-units)); a hold begins and ends with the work of its target ([Holds](../Technical_Design/Interaction/_Interaction_Module.md#holds)).
- **Core:** the services of a network module are injected with its component, so its owner no longer hands them on. **Inventory** has one view for what lies in any inventory. Both were proposed in the review of step 6.

### Step 8: What Was Left Out

Step 8 brought back how a weapon is made: the hub [_Crafting_System](../GDD/02_Systems/Crafting/_Crafting_System.md) with [M_Quality](../GDD/02_Systems/Crafting/M_Quality.md), [M_Assembly](../GDD/02_Systems/Crafting/M_Assembly.md), [M_Weapon_Naming](../GDD/02_Systems/Crafting/M_Weapon_Naming.md) and [M_Weapon_Modifiers](../GDD/02_Systems/Crafting/M_Weapon_Modifiers.md), the strikes of [M_Processing_Mini_Game](../GDD/02_Systems/Processing/M_Processing_Mini_Game.md), the feature [F02_Weapon_Crafting](../GDD/01_Features/F02_Weapon_Crafting.md), the docs of the five components, the three weapons and the [assembly bench](../GDD/03_Entities/Props/Workstations/E_Assembly_Bench/E_Assembly_Bench.md), three interfaces ([UI_Assembly_Bench](../GDD/05_UI/Screens/UI_Assembly_Bench.md), [UI_Timing_Bar](../GDD/05_UI/Hud/UI_Timing_Bar.md), [UI_Weapon_Modifiers](../GDD/05_UI/Widgets/UI_Weapon_Modifiers.md)) and the [balancing sheet](../GDD/06_Balancing/Crafting.md). On the technical side the [Crafting module](../Technical_Design/Crafting/_Crafting_Module.md) is back, and Items, Processing, Interaction and UI got their parts of it. In the game the Essence Extractor, the Drawing Eye, the Spirit Stand and the assembly bench stand in the workshop beside the first nine stations; a player goes from ore and wood to a named sword, wand or staff with a Quality of their own making, works modifiers into it and puts it into its slot.

What stayed on `master`, and what it waits for. Each doc says itself what it waits for; this table links it, and holds what no doc owns:

| Left out | Waits for |
| --- | --- |
| Sixteen of the 24 modifiers; what a modifier does in a fight; fading; research | [M_Weapon_Modifiers › Waits](../GDD/02_Systems/Crafting/M_Weapon_Modifiers.md#waits-for-later-steps) |
| What Quality and Base Damage are good for | [M_Quality › Waits](../GDD/02_Systems/Crafting/M_Quality.md#waits-for-later-steps) |
| The attack of each weapon | [E_Sword](../GDD/03_Entities/Items/Weapons/E_Sword/E_Sword.md#waits-for-later-steps), [E_Wand](../GDD/03_Entities/Items/Weapons/E_Wand/E_Wand.md#waits-for-later-steps), [E_Staff](../GDD/03_Entities/Items/Weapons/E_Staff/E_Staff.md#waits-for-later-steps) |
| The helpers of the Spirit Stand, and an imp that makes a component | [_Prop_List › Waits](../GDD/03_Entities/Props/_Prop_List.md#waits-for-later-steps), [M_Processing_Mini_Game › Waits](../GDD/02_Systems/Processing/M_Processing_Mini_Game.md#waits-for-later-steps) |
| In the code of crafting | [_Crafting_Module › Waits](../Technical_Design/Crafting/_Crafting_Module.md#waits-for-later-steps) |
| The greybox generator. The prefabs of the three stations and the bench and their place in `Workshop` were made once by an editor script that is not kept | The first step whose content it writes |

What the build on `master` did differently, each told where it is built:

- **The parts of a weapon were fields of every unit** ([_Crafting_Module › Architecture](../Technical_Design/Crafting/_Crafting_Module.md#architecture--implementation-approaches)).
- **The bench was a class of its own** with three sockets. It is a station ([_Processing_Module › The Bench](../Technical_Design/Processing/_Processing_Module.md#the-bench)).
- **A strike was a press,** each kind of work a class with its settings, and the Core had a gauge to hold ([_Processing_Module › Strikes](../Technical_Design/Processing/_Processing_Module.md#strikes)).

The owner's decisions of 2026-12-31 in this step, each told in its doc:

- **The step has three parts** that can each be played: components, the bench, modifiers.
- **The three stations of the Core come with it.**
- **Letting go in the zone strikes,** the same at all three stations; whoever keeps holding skips it ([M_Processing_Mini_Game](../GDD/02_Systems/Processing/M_Processing_Mini_Game.md)).
- **The bench is used like a station, with a window** ([M_Assembly › Using the Bench](../GDD/02_Systems/Crafting/M_Assembly.md#using-the-bench)).
- **The material decides the modifier, and eight are in the game** ([M_Weapon_Modifiers](../GDD/02_Systems/Crafting/M_Weapon_Modifiers.md#the-modifiers)).
- **Nothing fades and nothing has to be researched** until expeditions and research are back.
- **Keen, Slayer and Layered keep their metals, a weapon cannot be taken apart, and the foundation adds nothing to Base Damage.**

Changed besides Crafting:

- **Items:** a Turned Shaft keeps the timber it was made from, so shafts of two timbers no longer stack ([M_Item › Equal Units](../GDD/02_Systems/Inventory/M_Item.md#equal-units)).
- **Interaction:** a hold can strike when it is let go ([_Interaction_Module › Struck Holds](../Technical_Design/Interaction/_Interaction_Module.md#struck-holds)), and an option carries the unit it is about.
- **Processing:** an ingredient can ask for a condition its material has no name for.

### Step 9: What Was Left Out

Step 9 brought back what the workshop works for: the hub [_Orders_System](../GDD/02_Systems/Orders/_Orders_System.md) with [M_Letter_Flow](../GDD/02_Systems/Orders/M_Letter_Flow.md) and [M_Commission_Criteria](../GDD/02_Systems/Orders/M_Commission_Criteria.md), the feature [F01_Commissions](../GDD/01_Features/F01_Commissions.md), five clients with their [roster](../GDD/03_Entities/NPCs/Clients/_Client_Roster.md), the [mailbox](../GDD/03_Entities/Props/Interactive/E_Mailbox_Nexus/E_Mailbox_Nexus.md), six interfaces and the [balancing sheet](../GDD/06_Balancing/Orders.md); and of Progression its hub with [M_Currencies](../GDD/02_Systems/Progression/M_Currencies.md). On the technical side the [Orders module](../Technical_Design/Orders/_Orders_Module.md) is back and the [Progression module](../Technical_Design/Progression/_Progression_Module.md) with the treasury, and Processing, Interaction and UI got their parts of it. In the game letters arrive at a mailbox of white blocks; a player reads them, makes a weapon, sends it, and the team is paid.

What stayed on `master`, and what it waits for. Each doc says itself what it waits for; this table links it, and holds what no doc owns:

| Left out | Waits for |
| --- | --- |
| Letters during an expedition, the letter guarantee, contracts, raws only from the doors the team owns, a treatment that has run out | [_Orders_System](../GDD/02_Systems/Orders/_Orders_System.md#waits-for-later-steps), [M_Letter_Flow](../GDD/02_Systems/Orders/M_Letter_Flow.md#waits-for-later-steps), [M_Commission_Criteria](../GDD/02_Systems/Orders/M_Commission_Criteria.md#waits-for-later-steps) |
| The Celestial Court | [_Client_Roster › Waits](../GDD/03_Entities/NPCs/Clients/_Client_Roster.md#waits-for-later-steps) |
| What gold buys, Emergency Tokens, blueprints and catalysts, saving | [M_Currencies › Waits](../GDD/02_Systems/Progression/M_Currencies.md#waits-for-later-steps) |
| Research and the rest of Progression, with the feature F05 | [_Progression_System › Waits](../GDD/02_Systems/Progression/_Progression_System.md#waits-for-later-steps) |
| In the code of both modules | [_Orders_Module › Waits](../Technical_Design/Orders/_Orders_Module.md#waits-for-later-steps), [_Progression_Module › Waits](../Technical_Design/Progression/_Progression_Module.md#waits-for-later-steps) |
| The greybox generator. The mailbox, its place in `Workshop`, the object with the letters and the treasury, and `Settings_Orders` were made once by an editor script that is not kept; the clients are written by one that is | The first step whose content it writes |

What the build on `master` did differently, each told where it is built:

- **A letter had a list of criteria,** each a kind and a number ([_Orders_Module › Architecture](../Technical_Design/Orders/_Orders_Module.md#architecture--implementation-approaches)).
- **What the team can make** was written into every stock and modifier by the generator, as lists of raws and researches. It is worked out from the stations ([_Processing_Module › What Can Be Made](../Technical_Design/Processing/_Processing_Module.md#what-can-be-made)).
- **The weapon was the one in the hands,** and the mailbox had a request of its own ([_Interaction_Module › Handing Over](../Technical_Design/Interaction/_Interaction_Module.md#handing-over)).
- **The treasury** was one job of a manager that had four ([_Progression_Module › Architecture](../Technical_Design/Progression/_Progression_Module.md#architecture--implementation-approaches)).

The owner's decisions of 2026-12-31 in this step, each told in its doc:

- **Two parts** that can each be played: the letters with all their clients, and the pinned letter.
- **The player picks the weapon, and the game does not warn** ([M_Letter_Flow › Sending a Weapon](../GDD/02_Systems/Orders/M_Letter_Flow.md#sending-a-weapon)). Weapons in the weapon slots are not offered.
- **A letter is no item** ([M_Letter_Flow › On the Board](../GDD/02_Systems/Orders/M_Letter_Flow.md#on-the-board)). It had become one with step 4.
- **Letters by the size of the team, and an easy first letter** ([M_Letter_Flow › Arrival](../GDD/02_Systems/Orders/M_Letter_Flow.md#arrival)). Deadlines and penalties are on from the start.
- **Five clients, two of them from a low reputation on** ([Orders › Clients](../GDD/06_Balancing/Orders.md#clients)).
- **A letter asks for all the stations can make, from the start,** and for no Base Damage ([M_Commission_Criteria](../GDD/02_Systems/Orders/M_Commission_Criteria.md)).
- **Pieces need not be alike, and the Flawless bonus is for more than was asked** ([M_Letter_Flow › Pay](../GDD/02_Systems/Orders/M_Letter_Flow.md#pay)).
- **Gold and reputation are counted and shown, and buy nothing yet;** clients pay nothing else ([M_Currencies](../GDD/02_Systems/Progression/M_Currencies.md)).
- **Progression came back early** with the treasury alone.

Changed besides Orders and Progression:

- **A screen that belongs to a target** closes in one place when the target is lost ([_UI_Module › Navigation](../Technical_Design/UI/_UI_Module.md#navigation)). The window of a storage did it for itself.
- **Interaction** has an intent for a unit that a player picks for something ([_Interaction_Module › Handing Over](../Technical_Design/Interaction/_Interaction_Module.md#handing-over)).
- **Messages** have an interface ([UI_Messages](../GDD/05_UI/Hud/UI_Messages.md)), which waited for the first system with something to tell.
- **The test board** with its note is gone.

### Step 10: What Was Left Out

Step 10 brought back how stations and storages come onto the floor: the hub [_Building_System](../GDD/02_Systems/Building/_Building_System.md) with [M_Station_Building](../GDD/02_Systems/Building/M_Station_Building.md), its [balancing sheet](../GDD/06_Balancing/Building.md), the interfaces [UI_Building_Menu](../GDD/05_UI/Screens/UI_Building_Menu.md) and [UI_Placement_Preview](../GDD/05_UI/World/UI_Placement_Preview.md), and the hint and the messages of building. On the technical side the [Building module](../Technical_Design/Building/_Building_Module.md) is new, and Processing, Orders, Interaction, Inventory, Progression and UI got their parts of it. In the game five stations and a Raw Shelf stand around the assembly bench at the start; a player builds every other station and storage out of the menu, moves what stands and takes it down, and the letters follow what stands.

What stayed on `master`, and what it waits for. Each doc says itself what it waits for; this table links it, and holds what no doc owns:

| Left out | Waits for |
| --- | --- |
| Void rooms with floors of their own, what is researched, what sits on a piece and leads to it, saving | [M_Station_Building › Waits](../GDD/02_Systems/Building/M_Station_Building.md#waits-for-later-steps), [_Building_Module › Waits](../Technical_Design/Building/_Building_Module.md#waits-for-later-steps) |
| The price and the size of the stations that are not in the game yet. `master` has a price for each tier of the technology tree | Each with its station |
| The rest of `Automation`: imps and links | Came back changed with step 11 |
| The workshop as a place ([L00_Workshop](../GDD/04_Locations/L00_Workshop/L00_Workshop.md)): the hall, its walls and exits. The building floor has the lanes of the hall already, between exits that are not there | Exploration |
| The greybox generator. The pieces and their targets on the prefabs, the floor and the starting layout in `Workshop`, `Settings_Building` and the prefabs of the preview were made once by an editor script that is not kept; the definitions of the pieces are written by one that is | The first step whose content it writes |

What the build on `master` did differently, each told where it is built:

- **Building was one half of a module `Automation`** without a system in the design. It is a module and a system of its own ([_Building_Module › Architecture](../Technical_Design/Building/_Building_Module.md#architecture--implementation-approaches)).
- **A piece was lifted and carried,** by a grip on its corner, and only when nothing lay on it. It stays and works until it is set down in its new place.
- **The raws were paid from shelves of the hall** that held every raw as a number (`WorkshopStorage`). There are none: the storages that stand pay, and before them the backpack.
- **What the team can make** was asked of every station of the game until this step. It is asked of those that stand ([_Processing_Module › What Can Be Made](../Technical_Design/Processing/_Processing_Module.md#what-can-be-made)).

The owner's decisions of 2027-01-01 in this step, each told in its doc:

- **Raws and gold:** the five stations of the start cost raws only, all others gold too, and taking down gives both back ([What Building Costs](../GDD/02_Systems/Building/M_Station_Building.md#what-building-costs)).
- **The backpack pays first, then the storages** ([Where It Is Taken From](../GDD/02_Systems/Building/M_Station_Building.md#where-it-is-taken-from)).
- **Five stations and a Raw Shelf at the start,** and everything can be built from the start ([The Start](../GDD/02_Systems/Building/M_Station_Building.md#the-start)).
- **Moving and taking down are never refused** for what lies in a station or a storage ([Rearranging](../GDD/02_Systems/Building/M_Station_Building.md#rearranging)).
- **Rearranging is a state that begins in the menu,** and no grip and no option of the station.
- **Letters on the board stay** when a station they need goes ([M_Commission_Criteria](../GDD/02_Systems/Orders/M_Commission_Criteria.md#only-what-the-team-can-make)).
- **Two parts:** the floor with building, moving and taking down; then Blasting Powder beside a fire ([Neighbours](../GDD/02_Systems/Building/M_Station_Building.md#neighbours)).

Changed besides Building:

- **The inputs can be given other targets for a while** ([_Interaction_Module › Focus](../Technical_Design/Interaction/_Interaction_Module.md#focus)).
- **A button of the game and the one of the same name behind a screen** are one only on the devices where both have one ([_Core_Module › Key Bindings](../Technical_Design/Core/_Core_Module.md#key-bindings)).
- **What slides off a station** lands in the free cell in front of it.
- **The scene:** the stations and storages that stood in rows are gone, the bench stands in the middle of the building floor, and the mailbox at its near edge. The test items have stacks of the raws that buildings cost.

### Step 11: What Was Left Out

Step 11 brought back what works without a player: the hub [_Transport_System](../GDD/02_Systems/Transport/_Transport_System.md) with [M_Helpers](../GDD/02_Systems/Transport/M_Helpers.md) and [M_Material_Transport](../GDD/02_Systems/Transport/M_Material_Transport.md), its [balancing sheet](../GDD/06_Balancing/Transport.md), the interface [UI_Lines](../GDD/05_UI/World/UI_Lines.md), and the imp at its station ([M_Material_Processing › Imps](../GDD/02_Systems/Processing/M_Material_Processing.md#imps)). On the technical side the [Transport module](../Technical_Design/Transport/_Transport_Module.md) is new, and Processing, Building, Interaction, Inventory and UI got their parts of it. In the game the Spirit Stand makes and merges imps, pixies and nixies; a player sets them in a mode of its own and lays their lines, and a chain runs by itself from a raw to a component.

What stayed on `master`, and what it waits for. Each doc says itself what it waits for; this table links it, and holds what no doc owns:

| Left out | Waits for |
| --- | --- |
| Helpers that come with a void room, a contract or the merchant; lines in a void room; saving helpers and lines | [M_Helpers › Waits](../GDD/02_Systems/Transport/M_Helpers.md#waits-for-later-steps), [M_Material_Transport › Waits](../GDD/02_Systems/Transport/M_Material_Transport.md#waits-for-later-steps), [_Transport_Module › Waits](../Technical_Design/Transport/_Transport_Module.md#waits-for-later-steps) |
| `Test_Labs`, the scenes with running chains for every tier | Exploration, whose combat arena is one of them |
| The greybox generator. The perches, the seats and the helper targets on the prefabs, the sender and the view in `Workshop`, `Settings_Transport` and the prefabs of the threads were made once by editor scripts that are not kept | The first step whose content it writes |

What the build on `master` did differently, each told where it is built:

- **Imps walked and carried,** and channels, hoppers and pipes were links. The design had replaced both already ([_Transport_Module › Architecture](../Technical_Design/Transport/_Transport_Module.md#architecture--implementation-approaches)). Nothing of that code came back, the finding of ways neither.
- **Lines were one list of the floor,** and a stop was the number of a piece and a port. A perch has its own line now.

The owner's decisions of 2027-01-01 in this step, each told in its doc:

- **Three parts:** imps with the Spirit Stand, pixies with their lines, nixies.
- **Helpers are set and lines laid in a mode of its own** ([The Helpers Mode](../GDD/02_Systems/Transport/M_Helpers.md#the-helpers-mode)).
- **Kiln, Forge and Crucible are tall** ([Flight Heights](../GDD/02_Systems/Transport/M_Material_Transport.md#flight-heights)).
- **The Spirit Stand makes helpers by hand** ([Making and Merging](../GDD/02_Systems/Transport/M_Helpers.md#making-and-merging)).
- **Pixies carry components, and a Rack takes them** ([M_Material_Storage](../GDD/02_Systems/Inventory/M_Material_Storage.md#the-five-storages)). Joining weapons stays with the players.
- **An imp rests while a player holds** ([M_Material_Processing › Imps](../GDD/02_Systems/Processing/M_Material_Processing.md#imps)).
- **Helpers go into the backpack** when what they sit on is taken down ([Moving and Taking Down](../GDD/02_Systems/Transport/M_Helpers.md#moving-and-taking-down)).
- **What cools or sets waits** until a job begins with it at once and by itself ([What Is Sent, and When](../GDD/02_Systems/Transport/M_Material_Transport.md#what-is-sent-and-when)).

Changed besides Transport:

- **A hold can go on from what somebody else has done** ([_Interaction_Module › Holds](../Technical_Design/Interaction/_Interaction_Module.md#holds)).
- **Every piece has a number** that names it for the whole session ([_Building_Module › Pieces](../Technical_Design/Building/_Building_Module.md#pieces)).
- **The building menu** redraws a few times a second at most.
- **The focus of the inputs has an owner,** so that several modes can use it without knowing each other ([_Interaction_Module › Focus](../Technical_Design/Interaction/_Interaction_Module.md#focus)).

### Step 12: What Was Left Out

Step 12 made the workshop a campaign of its own: the hub [_Progression_System](../GDD/02_Systems/Progression/_Progression_System.md) with [M_Research](../GDD/02_Systems/Progression/M_Research.md), [M_Void_Merchant](../GDD/02_Systems/Progression/M_Void_Merchant.md) and the new [M_Workshop_Save](../GDD/02_Systems/Progression/M_Workshop_Save.md), the feature [F05_Shop_Progression](../GDD/01_Features/F05_Shop_Progression.md), the [merchant](../GDD/03_Entities/Props/Interactive/E_Void_Merchant/E_Void_Merchant.md), five interfaces and the [balancing sheet](../GDD/06_Balancing/Progression.md). On the technical side the [Progression module](../Technical_Design/Progression/_Progression_Module.md) has all of it but saving, which is in [Core](../Technical_Design/Core/_Core_Module.md#saving) with a part in every module that keeps something. In the game a team begins with five stations and raws for a few swords, earns gold, buys raws, pays for research with its weapons, builds what it has researched, leaves and finds all of it again.

With it came the three stations and the two modifiers that Tier II lacked: the Bramble Vat, the Whirling Cauldron, the Rivet Stamp, Swift and Forked.

What stayed on `master`, and what it waits for. Each doc says itself what it waits for; this table links it, and holds what no doc owns:

| Left out | Waits for |
| --- | --- |
| Tiers IV to VIII, what else a tier opens, a treatment that has faded | [M_Research › Waits](../GDD/02_Systems/Progression/M_Research.md#waits-for-later-steps) |
| Magic Doors and void rooms for gold, Emergency Tokens, blueprints and catalysts | [M_Currencies › Waits](../GDD/02_Systems/Progression/M_Currencies.md#waits-for-later-steps), [F05 › Waits](../GDD/01_Features/F05_Shop_Progression.md#waits-for-later-steps) |
| The cut mechanic `M_Workshop_Tiers` | Nothing: it stays on `master` |
| In the code | [_Progression_Module › Waits](../Technical_Design/Progression/_Progression_Module.md#waits-for-later-steps) |
| The greybox generator. The lectern, the racks and the stall with their place in `Workshop` were made once by an editor script that is not kept; the researches and the goods are written by ones that are | The first step whose content it writes |

What the build on `master` did differently, each told where it is built:

- **The merchant was a module of its own,** `Market`, whose goods handed themselves over to three places. All goods are units that go into a backpack now ([_Progression_Module › Architecture](../Technical_Design/Progression/_Progression_Module.md#architecture--implementation-approaches)).
- **The racks took the first weapon that counted,** and the shelves of the hall the raws that were bought.
- **Little was saved:** what lay in a station, the letters and the backpacks were not.
- **Saves of `master` are not read.** They lie in other files, which this branch never touches ([_Core_Module › Saving](../Technical_Design/Core/_Core_Module.md#saving)).

The owner's decisions of 2027-01-01 in this step, each told in its doc:

- **Progression before Combat** ([The Order](#the-order)).
- **Three full tiers,** with the content that Tier II lacked. Star-steel, Slayer and the Transmutation Circle wait for Tier V ([M_Research › The Tree](../GDD/02_Systems/Progression/M_Research.md#the-tree)).
- **The team works for one research at a time,** and the player picks the weapon that pays ([The Armoury](../GDD/02_Systems/Progression/M_Research.md#the-armoury)).
- **Raws are always on sale,** and a poor team gets a free bundle ([M_Void_Merchant](../GDD/02_Systems/Progression/M_Void_Merchant.md)).
- **Three places for workshops** ([Several Workshops](../GDD/02_Systems/Progression/M_Workshop_Save.md#several-workshops)).
- **Raws for a few swords at the start, and no gold** ([Progression › The Start](../GDD/06_Balancing/Progression.md#the-start)).
- **The workshop remembers what each player has** ([Players](../GDD/02_Systems/Progression/M_Workshop_Save.md#players)).
- **The larger backpack is bought at the stall,** and what is bought goes into the backpack ([Buying](../GDD/02_Systems/Progression/M_Void_Merchant.md#buying)).
- **The Academy and the Collectors** write from the same reputation as before ([Orders › Clients](../GDD/06_Balancing/Orders.md#clients)).

Changed besides Progression:

- **The free raws and test items have left the workshop.** Tests lay them when they need them ([_Inventory_Module › Test Content](../Technical_Design/Inventory/_Inventory_Module.md#test-content)).
- **Building, stations and letters** ask what is researched.
- **A target can take a pick that is no unit** ([_Interaction_Module › Handing Over](../Technical_Design/Interaction/_Interaction_Module.md#handing-over)).
- **An inventory can grow** while somebody looks at it ([_Inventory_Module › Player Inventory](../Technical_Design/Inventory/_Inventory_Module.md#player-inventory)).
- **A named modifier pays by its tier** ([Orders › Pay](../GDD/06_Balancing/Orders.md#pay)).
- **Every countdown** showed a second too much at full minutes, since step 1 ([_Core_Module › The Host Clock](../Technical_Design/Core/_Core_Module.md#the-host-clock)).
- **The test gate and the test crank** stand farther away from the floor, because the merchant's stall has the place beside them.

## Open Points for Later Steps

- **The rules of a session stand in a feature doc,** [F07_Co_Op › The Session](../GDD/01_Features/F07_Co_Op.md#the-session), by the owner's decision of 2026-12-30. A feature has no rules of its own by the docs' own rule, and these have no system: they want a mechanic doc once a second rule set about sessions appears.
- **The camera of the workshop needs a mechanic doc,** at the latest when the realm camera returns with Exploration ([_Movement_System › Open Questions](../GDD/02_Systems/Movement/_Movement_System.md#open-questions)).
- **The test tools have no doc of their own, and it is due.** `Armotheca.DevTools` is described in the Movement module's doc, the first that needed it ([_Movement_Module](../Technical_Design/Movement/_Movement_Module.md#unity-c-reference-code)), since step 3 also in the Interaction module's and since step 4 in the Items topic; the editor scripts are named in the UI, Networking and Items docs. One technical-only doc for both assemblies should take those tables.
- **Docs that return from `master` speak of named inventories and groups of slots** (the workstation inventory, the mob inventory, the node inventory). Each is rewritten when it returns: a group of slots there is an inventory here.
- **Docs that return from `master` link the storages in Processing.** `M_Material_Storage` stands in Inventory here, and its numbers in the sheet of Inventory. Where a doc that returns speaks of a raw storage that holds one raw only, correct it: the Raw Shelf mixes ([M_Material_Storage › Keeping to One Material](../GDD/02_Systems/Inventory/M_Material_Storage.md#keeping-to-one-material)).
- **`master` says "store" for a storage,** in its docs and in its code (`MaterialStore`, `StoreDefinition`, `store.rack`). Whatever returns says "storage".
- **The slot counts of `master` were balanced for one unit in a slot.** The player inventory has its new values since step 5, the storages since step 6 and the stations since step 7. The stack sizes themselves are first values ([Inventory › Stack Sizes](../GDD/06_Balancing/Inventory.md#stack-sizes)).

- **Raws from realms and raws from the merchant:** the merchant sells every raw of the reached tiers without end, because nothing else brings them. With Exploration it has to be decided what the merchant still sells ([M_Void_Merchant › Open Questions](../GDD/02_Systems/Progression/M_Void_Merchant.md#open-questions)), and then letters and the merchant ask one place which raws there are.
- **Saving a second floor or scene:** the sections `floor` and `loose` are one for the session. A void room or a realm needs an ID of its own, and a scene that closes in the middle of a session has to be saved as it goes ([_Core_Module › Saving](../Technical_Design/Core/_Core_Module.md#saving)).

## Rules for the Work

- **One system, one piece of work.** A system is brought back in a session of its own and ends with its eight points checked and its row in the table updated.
- **Nothing is carried over unread.** A doc or a file that comes back is read in full first. What is still right stays as it is; what is not is changed in the same piece of work.
- **The design leads.** Where code on `master` and the design differ, the code changes. Where the design has a gap, the owner of the game decides before the code is written.
- **The Vision is not in question** and is not changed by this plan.
