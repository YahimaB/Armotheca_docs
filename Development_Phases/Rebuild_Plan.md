# Rebuild Plan

> Part of the [Development Roadmap](Development_Roadmap.md) · Vision: [Vision](../GDD/00_Overview/Vision.md)

**Focus:** Bring the game and its docs back one system at a time, simple systems first, so that every system that is back has a design doc, a technical doc and code that agree.

**Contents:** [Why](#why) · [The Branches](#the-branches) · [What Was Emptied](#what-was-emptied) · [How a System Comes Back](#how-a-system-comes-back) · [The Order](#the-order) · [Step 1: What Was Left Out](#step-1-what-was-left-out) · [Step 2: What Was Left Out](#step-2-what-was-left-out) · [Open Points for Later Steps](#open-points-for-later-steps) · [Rules for the Work](#rules-for-the-work)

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

**Builds of both branches on one machine share the user settings.** A build of this branch that saves the settings writes them without the fields that are not back, such as the key bindings, so a `master` build on the same machine then reads their defaults. Nothing on this branch saves them before the settings screen is back.

## What Was Emptied

**In the docs:**

- `GDD/01_Features`, `GDD/02_Systems`, `GDD/03_Entities`, `GDD/04_Locations`, `GDD/05_UI`, `GDD/06_Balancing`
- `Technical_Design`

**In the game** (`Assets/_Project`):

- `Scripts` and `Tests`: all code, the greybox generator and the development tools included.
- `Data`, `Prefabs` and `Scenes`: content that the generator writes, and prefabs and scenes that need the code.

**Kept:** [Vision](../GDD/00_Overview/Vision.md), [Core_Loop](../GDD/00_Overview/Core_Loop.md), [Glossary](../GDD/00_Overview/Glossary.md) and the rest of `GDD/00_Overview`; `Art_Direction`; `Guidelines`; the docs' skills; in the game the art, audio and character assets, the settings, third-party code, packages and project settings.

Two things follow from what was kept:

- **Links wait.** The kept docs link docs that are not back yet. The link check counts such a link as waiting and fails only on a link whose target exists on neither branch.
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
| 3 | Interaction | Targeting, the three inputs, prompts, and targets that are used and hold no items: a gate that opens, a screen that opens. With it the UI base and navigation, and the first screens: main menu, lobby, join and settings. Moving items comes with step 5 | Not started |
| 4 | Items | What an item and a unit are; material states, containers and conditions; the item list | Not started |
| 5 | Inventory | The inventory model, the scene inventory and the player inventory; the presses that take and give | Not started |
| 6 | Storage | The storage inventory and the stores | Not started |
| 7 | The complex systems | Stations, transport, crafting, orders, exploration, combat, progression, endgame, market. Each is recreated on the systems above; their order is set when step 6 is done | Not started |

UI comes back with the system it shows: the prompt with Interaction, the backpack screen with Inventory. The screens of Networking are the exception: they need the UI base, which comes with Interaction, so they return in step 3.

### Step 1: What Was Left Out

Step 1 brought back the [Technical Overview](../Technical_Design/Technical_Overview.md), the [module map](../Technical_Design/_Module_Map.md), the eight [architecture docs](../Technical_Design/Architectures/_Architecture_Map.md), [Core](../Technical_Design/Core/_Core_Module.md) with [Dependency_Injection](../Technical_Design/Core/Dependency_Injection.md), and [Networking](../Technical_Design/Networking/_Networking_Module.md). Each of these docs says what it waits for, in a closing section or in place. In the game the project compiles, a host starts a session and a second process joins it.

What stayed on `master`, and what it waits for. A technical doc says itself what it waits for; this table links it, and holds what no technical doc owns:

| Left out | Waits for |
| --- | --- |
| In Core: item types, ports, helpers, settings fields and texts of systems that are not back | [_Core_Module › Waits for Later Steps](../Technical_Design/Core/_Core_Module.md#waits-for-later-steps) |
| In Networking: every screen, and what needs a player character or definitions | [_Networking_Module › Not Built](../Technical_Design/Networking/_Networking_Module.md#not-built) |
| Containers of later systems; realm, lab and art scenes | [Dependency_Injection › Waits](../Technical_Design/Core/Dependency_Injection.md#waits-for-later-steps), [Application_Architecture › Waits](../Technical_Design/Architectures/Application_Architecture.md#waits-for-later-steps) |
| Rules and sections of the other architecture docs | Said in each doc, in a closing section or in place |
| The greybox generator. `PF_RootScope`, the settings assets, the scenes `Boot`, `MainMenu` and `Workshop` and the installer lists of the scopes are made by hand until it is back | The first step whose content it writes |
| `Armotheca.DevTools`: the game driver, the client bot that plays a scenario in the second process, and the labs | Step 2 brought the driver's key presses and one scenario of the bot; the rest with the systems it drives |
| Tests of absent systems. Kept and adapted: `SessionTests`, `RegistrationTests`, two checks of `ContentTests`, `ContainerTests`, `TwoPlayerTests`. New: `AnchorTests`, `CoreTests`, `HostClockTests`, `LobbyTests`, `JoinHandshakeTests`. `MenuTests` waits for the screens | With their systems |

Two things were changed that are not Core or Networking:

- **`Assets/ThirdParty/ItemCells` is not compiled.** It needs `ItemCategory` from Core. Its assembly has the define constraint `ARMOTHECA_ITEMS`, which nothing sets; step 4 takes the constraint out. Recorded in `Assets/ThirdParty/README.md`.
- **The build list** of the project holds the three scenes that exist.

### Step 2: What Was Left Out

Step 2 brought back the design of [Movement](../GDD/02_Systems/Movement/_Movement_System.md) with its four mechanics, [E_Player](../GDD/03_Entities/Player/E_Player/E_Player.md) and the [balancing sheet](../GDD/06_Balancing/Movement.md); the [Movement module](../Technical_Design/Movement/_Movement_Module.md); and in Core the input service with its contexts ([_Core_Module › Input](../Technical_Design/Core/_Core_Module.md#input)). In the game every player of a session gets a character of white blocks in `Workshop`, a camera follows the local one, and it walks, sprints, jumps and rolls with keyboard and mouse and with a gamepad.

What stayed on `master`, and what it waits for. Each doc says itself what it waits for; this table links it, and holds what no doc owns:

| Left out | Waits for |
| --- | --- |
| In the design of movement and of the player | [_Movement_System › Waits](../GDD/02_Systems/Movement/_Movement_System.md#waits-for-later-steps), [M_Roll › Waits](../GDD/02_Systems/Movement/M_Roll.md#waits-for-later-steps), [E_Player › Waits](../GDD/03_Entities/Player/E_Player/E_Player.md#waits-for-later-steps) |
| In Movement | [_Movement_Module › Waits for Later Steps](../Technical_Design/Movement/_Movement_Module.md#waits-for-later-steps) |
| The rest of input, the saved key bindings among it. They return in step 3, because nothing can change or show a binding before | [_Core_Module › Waits for Later Steps](../Technical_Design/Core/_Core_Module.md#waits-for-later-steps) |
| Input actions that nothing reads: interact, options, the menus. The asset `IA_Player` holds the five actions of Movement; the others come back from `master` with their IDs | The system that reads each |
| The greybox generator. `PF_Player`, the camera and the Movement installer on `PF_RootScope`, the spawn points in `Workshop` and the asset `Settings_Movement` were made once by an editor script that is not kept | The first step whose content it writes |
| The rest of `Armotheca.DevTools`: every bot scenario but `move`, the driver's warps and actions, the labs | The systems they drive |

What the build on `master` did differently, each told where it is built:

- **Input** was `GameplayInput` in Movement, which counted open interfaces ([_Core_Module › Input](../Technical_Design/Core/_Core_Module.md#input)).
- **The loop that changes the movement state** sat in a component, and the states and the motor had no test ([_Movement_Module › Architecture](../Technical_Design/Movement/_Movement_Module.md#architecture--implementation-approaches)).
- **The movement state** was a variable the owner wrote ([_Movement_Module › Networking](../Technical_Design/Movement/_Movement_Module.md#networking)).
- **Carrying** slowed a player and blocked the roll. Nothing a player carries touches movement now.

One thing was changed that is not Movement: a build in batch mode is held to 60 frames per second ([_Core_Module › User Settings](../Technical_Design/Core/_Core_Module.md#user-settings)).

## Open Points for Later Steps

- **Two lobby rules need a home in the design.** The game may start when everybody is ready, and a host alone may always start; and every player in a session has a colour of their own. A player sees both, and they stand only in [_Networking_Module › The Lobby](../Technical_Design/Networking/_Networking_Module.md#the-lobby). They belong in the co-op feature doc, [F07_Co_Op](../GDD/01_Features/F07_Co_Op.md), when it returns.
- **The camera of the workshop needs a mechanic doc,** at the latest when the realm camera returns with Exploration ([_Movement_System › Open Questions](../GDD/02_Systems/Movement/_Movement_System.md#open-questions)).
- **The test tools have no doc of their own.** `Armotheca.DevTools` is described in the Movement module's doc, the first that needed it ([_Movement_Module](../Technical_Design/Movement/_Movement_Module.md#unity-c-reference-code)). With more scenarios it wants a technical-only doc.

## Rules for the Work

- **One system, one piece of work.** A system is brought back in a session of its own and ends with its eight points checked and its row in the table updated.
- **Nothing is carried over unread.** A doc or a file that comes back is read in full first. What is still right stays as it is; what is not is changed in the same piece of work.
- **The design leads.** Where code on `master` and the design differ, the code changes. Where the design has a gap, the owner of the game decides before the code is written.
- **The Vision is not in question** and is not changed by this plan.
