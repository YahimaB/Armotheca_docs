# Rebuild Plan

> Part of the [Development Roadmap](Development_Roadmap.md) · Vision: [Vision](../GDD/00_Overview/Vision.md)

**Focus:** Bring the game and its docs back one system at a time, simple systems first, so that every system that is back has a design doc, a technical doc and code that agree.

**Contents:** [Why](#why) · [The Branches](#the-branches) · [What Was Emptied](#what-was-emptied) · [How a System Comes Back](#how-a-system-comes-back) · [The Order](#the-order) · [Rules for the Work](#rules-for-the-work)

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
3. **Its technical doc is back and matches the design.** Its reference code is the code that is built, not an older shape with a status list.
4. **Its code is back and matches the technical doc.** A file is taken from `master` together with its `.meta` file, so that prefabs and scenes find it again, and then changed. Code that the design no longer has does not come back.
5. **Its generated content is back:** the part of the generator that writes it, and what it writes.
6. **It compiles, and its tests pass.** The tests are run on this branch.
7. **It can be tried:** a scene exists in which the system can be seen working, with the systems before it.
8. **The link check shows no broken link.** Waiting links are fine.

A system depends only on systems that are back. Where its docs or its code on `master` need a system that comes later, that part stays out until the later system returns, and the doc says what is missing.

## The Order

| Step | System | What comes back | Status |
| --- | --- | --- | --- |
| 1 | Core and Networking | The technical overview, the architecture docs, the Core and Networking modules: scopes, the host clock, session and lobby. No design doc of its own | Not started |
| 2 | Movement | Walk, sprint, jump, roll; the player character | Not started |
| 3 | Interaction | Targeting, the three inputs, prompts, and targets that are used and hold no items: a gate that opens, a screen that opens. Moving items comes with step 5 | Not started |
| 4 | Items | What an item and a unit are; material states, containers and conditions; the item list | Not started |
| 5 | Inventory | The inventory model, the scene inventory and the player inventory; the presses that take and give | Not started |
| 6 | Storage | The storage inventory and the stores | Not started |
| 7 | The complex systems | Stations, transport, crafting, orders, exploration, combat, progression, endgame, market. Each is recreated on the systems above; their order is set when step 6 is done | Not started |

UI comes back with the system it shows: the prompt with Interaction, the backpack screen with Inventory.

## Rules for the Work

- **One system, one piece of work.** A system is brought back in a session of its own and ends with its eight points checked and its row in the table updated.
- **Nothing is carried over unread.** A doc or a file that comes back is read in full first. What is still right stays as it is; what is not is changed in the same piece of work.
- **The design leads.** Where code on `master` and the design differ, the code changes. Where the design has a gap, the owner of the game decides before the code is written.
- **The Vision is not in question** and is not changed by this plan.
