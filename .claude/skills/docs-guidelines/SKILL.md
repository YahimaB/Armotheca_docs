---
name: docs-guidelines
description: "Writes and maintains Armotheca production standards in Guidelines/: asset structure and naming, code naming, UI composition, technical 3D modeling rules and the concept-art prompts of each location. Use for conventions, budgets and checklists that every contributor must follow, whatever the feature."
---

# Guidelines documents

Rules shared by all documents, boundaries between types, and the link check: [docs-routing](../docs-routing/SKILL.md).

## Rules

- Write requirements with concrete values, not preferences or discussion.
- Use tables for budgets, prefixes and per-asset rules. Give one correct example and, where useful, one incorrect.
- Extend an existing guideline. Add a file only for a new discipline (`Audio_Guidelines.md`, `Code_Style.md`), from the [Guideline](templates/Guideline.md) template.
- Each location has its own folder, `Art_Direction/04_Locations/<Location ID>/`: its concept-art prompts in `<Location ID>_Prompts.md`, its plan and blockout if it has them, and kept pictures in `Art/`. Each prompt stands alone, with style and exclusions in it; a new prompt takes them from the `STYLE` and `NEGATIVE` pieces of [docs-art-direction](../docs-art-direction/SKILL.md).

## Workflow

1. Read the whole guideline before changing it. Other docs cite its section numbers, so append or renumber deliberately.
2. After renumbering a section or renaming a rule, search all docs for `§<n>` and the old term, and update them.
3. When a convention changes (prefix, folder, budget), tell the user which assets in `Armotheca_unity/Assets` no longer comply. Don't rename assets from here.

## Checks

- Every reference image cited by ID (`GC_1`) exists in `Art_Direction/00_Basics/References/`.
