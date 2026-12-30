---
name: docs-technical-design
description: "Writes and maintains Armotheca technical-design documents in Technical_Design/: module docs, topics, cross-module architecture docs, the module map and the Technical Overview, traced to the GDD docs they implement. Use for code architecture, implementation approaches, data assets, networking authority, events, performance targets, stack decisions and Unity C# reference code."
---

# Technical Design documents

Organised by code module, because the code is.

- Rules shared by all documents, boundaries between types, and the link check: [docs-routing](../docs-routing/SKILL.md).
- Read [Technical_Overview](../../../Technical_Design/Technical_Overview.md) first, then [_Module_Map](../../../Technical_Design/_Module_Map.md) to find the module that owns the work. For work that spans modules, also read [_Architecture_Map](../../../Technical_Design/Architectures/_Architecture_Map.md).

## Document types

Read the template before creating or restructuring a document. Its `File:` comment gives the folder and file name.

| Document | Holds | Template |
| --- | --- | --- |
| Module | How one module is built | [Module](templates/Module.md) |
| Topic | One subject of a module that needs its own approaches and trade-offs | [Topic](templates/Topic.md) |
| Architecture | Structure and rules that span modules, at one level | [Architecture](templates/Architecture.md) |
| Module map | Which module implements each GDD doc | [Module_Map](templates/Module_Map.md) |

Entities and UI have no technical docs of their own: the module that owns their behaviour has a section for them, and `_Module_Map.md` records where.

## Rules

1. **Trace both ways.** The Scope table lists every GDD ID the module implements, with the section that does it; the GDD doc's `Technical:` link points back to that section. A section that traces to nothing is technical-only (say so) or a gap.
2. **No design values.** Link GDD rules and balancing tables; never restate them. The Data section maps each definition field to the table that supplies it.
3. **Conflicts.** When documents disagree, apply the order of authority in `_Architecture_Map.md` and correct the lower one, or raise the conflict with the user.
4. **Approaches.** Consider at least two when the choice isn't obvious.
   - The selected approach keeps its key statements and key decisions, as lists of single statements, never paragraphs.
   - Each rejected or superseded approach is one line: its name and why it lost.
   - A new approach takes the next letter.
5. **Reference code is the build.** A listing whose first line is `// <path>.cs` is the file of that path under `Assets/_Project/Scripts` of the game repository, whole and unchanged.
   - A module's docs list only its contracts: interfaces other modules implement or call; base classes other modules derive from; small shared types that are part of those contracts. When in doubt, leave the listing out. The one exception is the installer in [Dependency_Injection](../../../Technical_Design/Core/Dependency_Injection.md#unity-c-reference-code), the example of how a module registers.
   - Every other file of the module is a row in a table under the same heading: `File | What it holds`, with the path from `Assets/_Project/Scripts` and one line on what it is for. Each file is listed or in a table, in exactly one doc. The full source is in the game repository.
   - What a reader needs from a file that is not listed (a rule, an order of calls, a limit) stands in a section of the doc.
   - Compare the listings with the files from `Armotheca_docs/`: `python3 .claude/skills/docs-technical-design/scripts/check_reference_code.py`. With `--write` it rewrites the listings from the files. Never edit a listing by hand.
   - Each type appears in one document; others link it.
   - Prose doesn't retell the code.
   - Names and member order follow [Code_Style](../../../Guidelines/Code_Style.md).
6. **Stack-wide decisions** (engine, netcode, UI framework, save format) go in the Technical Overview; undecided ones in its Open Technical Decisions table.
7. **A new module** needs the user's approval. Every step, in the docs and in the code: [Module_Architecture › Adding a Module](../../../Technical_Design/Architectures/Module_Architecture.md#adding-a-module).

## Workflow

1. Read the GDD docs the work implements (system hub, mechanics, entities, UI) and the balancing tables they link. List every rule the code must honour. If a GDD doc is missing, write it first.
2. Extend the owning module's doc, or add a topic and link it from the module doc.
3. Update the Scope table, the GDD docs' `Technical:` links and `_Module_Map.md`.
4. When a shared type, namespace or principle changes, update `Core` or the Technical Overview, then search all technical docs for affected code.

## Checks

- Every GDD system, entity and UI doc appears in `_Module_Map.md`.
- Scope tables and GDD `Technical:` links agree in both directions.
