---
name: docs-art-direction
description: "Writes and maintains Armotheca art direction in Art_Direction/: the target look (stylised realism and its tiers), colour, light, glow, shapes, materials, characters and creatures, the look of VFX and UI, reference images, reusable prompt pieces for image AI and how concept art is produced. Use for any rule about how something looks, and for any reusable piece of prompt text."
---

# Art direction documents

Rules shared by all documents, boundaries between types, and the link check: [docs-routing](../docs-routing/SKILL.md). The index of these docs: [_Art_Map](../../../Art_Direction/_Art_Map.md).

## Rules

- **Short.** A basics doc stays under about 100 lines. Cut something before adding something.
- **Checkable.** Every rule can be answered with yes or no on an asset or a picture. Write a value, a hex colour or a tier name, not an adjective.
- **The decision, not the debate.** No history of how a rule came about, and no image without a rule attached.
- **One rule, one place.** Each rule lives in one basics doc; the others link to it.
- **Tiers first.** A rule about thickness, bevel or surface detail names the tier it applies to (World, Set, Hand: [Style §2](../../../Art_Direction/00_Basics/Style.md#2-target-look)).
- **Sections** are numbered, so other docs can cite them (`Style §2`). `Prompt Pieces` and then `Open Questions` come last.
- **Prompt pieces** are the only prompt text in a basics doc. Each has a name in capitals, in bold code (`STYLE`), followed by a `text` code block that can be pasted unchanged; a slot to fill is written `<like this>`. How pieces are joined: [Prompting §3](../../../Art_Direction/00_Basics/Prompting.md#3-building-a-prompt).
- **References.** Screenshots go in `00_Basics/References/<Source>/`, prefixed per source (`AF_1.jpg`), each with a Take and Change entry in [References](../../../Art_Direction/00_Basics/References/References.md).
- Add a basics doc only for a new subject, from the [Basics](templates/Basics.md) template, and register it in `_Art_Map.md` with its prompt pieces.

## Workflow

1. Read [Style](../../../Art_Direction/00_Basics/Style.md) and the whole doc you change.
2. When a rule changes, change the prompt pieces that state it in the same change.
3. After renumbering a section or renaming a prompt piece, search all docs and skills for `§<n>` and the old name, and update them.
4. A change to the tier values or materials affects models: tell the user which rules in `Guidelines/Modeling_Guidelines.md` it touches.

## Checks

- Every prompt piece listed in `_Art_Map.md` exists under that name, and every piece in a doc is listed there.
- Every reference image cited by ID (`GC_1`) exists in `Art_Direction/00_Basics/References/`.
