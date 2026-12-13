---
name: docs-gdd
description: "Writes and maintains Armotheca game-design documents in GDD/: features, systems, mechanics, entities and their Art docs, rosters, locations, UI, balancing sheets and the overview docs (Vision, Core Loop, Glossary, Changelog). Use for game rules, player experience, screens, tuning values, concept art records (Selected, History), modeling requirements of one entity or group, and open design questions."
---

# GDD documents

The GDD is organised by type of thing, not by feature: features reuse the same mechanics, entities and screens.

- Rules shared by all documents, boundaries between types, and the link check: [docs-routing](../docs-routing/SKILL.md).
- Read [Vision](../../../GDD/00_Overview/Vision.md) first. Its Locked Constraints override every other document.

## Document types

Read the template before creating or restructuring a document. Its `File:` comment gives the folder and file name; the file name without `.md` is the ID.

| ID | Holds | Template |
| --- | --- | --- |
| `F<NN>_` | Feature: a hub that links the things it uses | [Feature](templates/Feature.md) |
| `_<System>_System` | System: how its mechanics interact and share state | [System_Hub](templates/System_Hub.md) |
| `M_` | Mechanic: one rule set the player acts through | [Mechanic](templates/Mechanic.md) |
| `E_` | Entity: a player, mob, client, item or prop, with its behaviour | [Entity](templates/Entity.md) |
| `E_<Name>_Art` | The look, modeling requirements and concept art of one entity | [Entity_Art](templates/Entity_Art.md) |
| `_<Folder>_Art` | Modeling requirements shared by a category or group | [Group_Art](templates/Group_Art.md) |
| `_<Category>_Roster`, `_<Category>_List` | The members of an entity category | [Roster](templates/Roster.md) |
| `L<NN>_` | Location: which props, mobs and nodes appear there, not how they behave | [Location](templates/Location.md) |
| `UI_` | One screen, HUD element, world-space display or widget | [UI](templates/UI.md) |
| `<System>` in `06_Balancing/` | Every number of a system | [Balancing](templates/Balancing.md) |

For a document in `00_Overview/`, read [Overview_Docs](references/Overview_Docs.md).

## Rules

1. **One thing, one place.** Write a rule, stat block or behaviour only in its owner doc. Elsewhere, link it with one line of context; never paraphrase it. When two docs hold the same content, keep the owner's and replace the other with a link.
2. **Features have no rules of their own.** A rule that seems to belong only to a feature becomes a mechanic.
3. **Numbers live in balancing sheets.** State the relationship ("damage scales with Quality tier") and link the table. The only numbers allowed in prose are the Vision's Locked Constraints.
4. **UI is linked, not described.** Features, mechanics, entities and locations link the `UI_` docs that show them. A screen that is needed but has no doc is a gap: note it there and add it to `_UI_Flow.md` as `Draft`.
5. **Entity art lives with the entity.** Every entity has its own folder. Its look goes in an optional Art doc beside the entity doc, linked from the entity's Art & Audio References. The [Entity_Art](templates/Entity_Art.md) template sets the format of every section, including Selected and History; [Concept_Art_Workflow §2](../../../Guidelines/Art_Direction/Concept_Art_Workflow.md#2-recording-results) sets which images and which prompt are recorded.
6. **IDs are stable.** Once other docs link to an ID, rename it only with the user's approval. An ID is never an asset name, even where prefixes match: the doc is `M_Assembly`, the material `M_Shop_AssemblyBench`.
7. **New folders are rare.** Add a system, entity category or UI category only when no existing one fits, and register it in its hub (a UI category in [UI_Composition §2](../../../Guidelines/UI_Composition.md#2-categories)).

## Workflow

1. **Classify.** Split mixed content by the table above: feature hub, mechanics, entities, UI, balancing rows.
2. **Find the owner.** Search `GDD/` by ID and by name. Extend the owner doc; create one only if none exists.
3. **Write** from the template.
4. **Link both ways.** The new doc links its hub and dependencies. In the same change, its hub (`_Feature_List`, system hub, roster, `_World_Map` or `_UI_Flow`), the features that use it and the locations where it appears link back. Do the same when a doc is renamed or cut.
5. **Propagate.** When a rule or value changes, search `Technical_Design/` and `Development_Phases/` for the old wording or value, and update or flag each hit. In an `Approved` or `Implemented` doc, also add a Changelog entry.
6. **Resolve questions.** An answered open question becomes a rule and leaves Open Questions.
7. **Define terms.** Add a project term to the Glossary the first time a doc uses it.

## Checks

- Every feature links at least one mechanic.
- Every mechanic is listed in its system hub and in at least one feature.
- Every entity appears in its roster, every location in `_World_Map.md`.
- In every Art doc, Selected links and images match History headings, and every History image exists in `Art/` under the matching name.
