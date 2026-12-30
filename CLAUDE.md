# Armotheca documentation

The design, technical design, guidelines, art direction and plans of Armotheca, in English Markdown. `README.md` is the hub: the folder structure and links to the main docs.

**This is the `rebuild` branch.** Docs come back one system at a time. In `Development_Phases/Rebuild_Plan.md`, "The Order" has the order and the state, "How a System Comes Back" the eight conditions. A doc that is missing here is on `master` (`git show master:<path>`). Bring it back only together with its system, and read it in full and correct it when you do.

## Before writing

The rules and templates are skills in `.claude/skills/`. If they are not in your skill list, read the `SKILL.md` files directly.

1. `docs-routing` always comes first: it decides which folder a document belongs to and holds the rules for names, links, statuses and deletion.
2. Then the skill of that folder: `docs-gdd`, `docs-technical-design`, `docs-guidelines`, `docs-art-direction` or `docs-development-phases`.

## Rules that are easy to miss

- **Every fact stands in one place.** Other docs link to it. Tuning values live only in the balancing sheets.
- **Never delete a document, or a section with content, without the user's yes.**
- **Pictures in `Art_Direction/` are approved ones only.** They are made and placed with the skill `image-reference-workflow` of the main repository; rules for prompts: `Art_Direction/00_Basics/Prompting.md`.
- `Development_Phases/Implementation_Status.md`, the build plan and the phase plans describe `master`, not this branch.

## Before you report

When all edits of the task are done, run the link check of `docs-routing` and fix what it reports. On this branch, links to docs that are not back yet count as "waiting" and are fine.
