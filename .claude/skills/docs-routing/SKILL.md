---
name: docs-routing
description: "Chooses which document type an Armotheca documentation request belongs to (GDD, Technical_Design, Guidelines, Art_Direction or Development_Phases) and holds the rules shared by all documents: file naming, language, sections, links, statuses, deletion and the link check. Use first for any request to write, update, move, rename, split, delete, review or index documentation in Armotheca_docs."
---

# Armotheca documentation

## Choose the type

1. Read `README.md` (the hub) and the target folder.
2. Choose by the question the document answers, not by the file the user mentions:

   | Question | Folder | Skill |
   | --- | --- | --- |
   | What does the player do, and why? | `GDD/` | `docs-gdd` |
   | How is it built in Unity? | `Technical_Design/` | `docs-technical-design` |
   | How must every contributor produce assets or code, whatever the feature? | `Guidelines/` | `docs-guidelines` |
   | How does it look, and how is a picture of it prompted? | `Art_Direction/` | `docs-art-direction` |
   | When, and in what order, does work happen? | `Development_Phases/` | `docs-development-phases` |

3. Split a request that touches several types into one document per type, and tell the user how it was split.
4. Still ambiguous: ask the user, offering the two closest types.
5. Read the type's skill before writing.

### Boundaries

| Content | Belongs to |
| --- | --- |
| New mechanic | `GDD/` first, then a section in its module's `Technical_Design/` doc. No C# in a GDD doc, no design rationale in a technical one; link instead |
| Design value (damage, price, lifespan) | `GDD/` |
| Runtime or platform budget (frame time, tick rate, bandwidth, draw calls, scene triangles) | `Technical_Design/` |
| Per-asset budget (polygons per model, bones, texel density, texture size) | `Guidelines/` |
| Week or deadline | `Development_Phases/` |
| Rule for one feature | That feature's doc; `Guidelines/` only when it applies to every asset or script of a kind |
| UI layout, states and feedback | `GDD/` |
| UI categories, element vocabulary and hierarchy naming | `Guidelines/UI_Composition.md` |
| UI view bindings and code | `Technical_Design/` |
| Look and modeling requirements of one entity or group, its prompt piece and selected pictures | Its section in `Art_Direction/01_Shared/` or `Art_Direction/02_Locations/<Location ID>/`; the entity doc in `GDD/` links to it |
| Visual style, colour, light, shape and surface rules, reference screenshots, prompt pieces, how concept art is produced | `Art_Direction/00_Basics/` |
| Technical rules for every model: budgets, LODs, texture sets, export | `Guidelines/Modeling_Guidelines.md` |
| Look, light, key shots and pictures of one place | `Art_Direction/02_Locations/<Location ID>/` |

## Shared rules

**Files**
- Name files and folders in `Capitalized_Words`: an underscore after the prefix and between words (`M_Sword_Swing.md`, `_Feature_List.md`, `Technical_Design/`). Acronyms stay uppercase (`UI_Assembly_Bench.md`). Numbers are their own word (`Phase_1_Core_Loop.md`), except in numbered IDs (`F01_`, `L02_`, `00_Overview`).
- Exceptions: `README.md`, images named by their source prefix (`AF_1.jpg`), and skill folders (kebab-case, required by Claude Code). Unity assets follow `Guidelines/Assets_Naming.md` instead.
- A GDD system and its code module share one name, one to one: `GDD/02_Systems/Combat/` ↔ `Technical_Design/Combat/` ↔ `Armotheca.Combat`. Add or rename both in the same change.
- Put images next to the document that uses them, or in the folder its type skill or template names.
- Don't touch `.obsidian/` or `.idea/`.

**Content**
- Write in English Markdown.
- Open every document as its template shows: properties if it has them, the `#` title, then a `>` line linking its parent and counterparts. Replace or remove every template comment.
- A `status` property is one of `Draft`, `Review`, `Approved`, `Implemented`, `Cut`.
- Leave out empty sections, including `UI` and `Open Questions`; no `None` or `-` placeholders. Keep a note when something is missing or planned.
- Split a document when it has two jobs, not because it is long.

**Links**
- Use relative Markdown links with the document's ID or title as text (`[M_Roll](../Movement/M_Roll.md)`), never `[[wikilinks]]`: they must work in Obsidian, on Git hosts and in Rider.
- Link only for navigation, for traceability (GDD `Technical:` ↔ module Scope table, `Required sources`), or where the reader needs the target to understand a rule. No "see also" links.

**Changes**
- Never delete a document, or a section that has content, without the user's confirmation. Moved content keeps its meaning.
- When a document is added, moved, renamed or removed, update the structure tree and Quick Navigation in `README.md` in the same change.
- After moving or renaming a file or a heading, fix every inbound link.
- `Armotheca_docs` is its own git repository. Commit only when asked.

## Link check

Run it once when all edits of a task are done, from `Armotheca_docs/`. Fix what it reports and run it again until it passes:

```bash
python3 .claude/skills/docs-routing/scripts/check_links.py
```

It reports links to missing files and missing headings (`#section`), in the documents and in these skills, and exits non-zero if there are any.
