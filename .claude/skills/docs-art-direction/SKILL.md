---
name: docs-art-direction
description: "Writes and maintains Armotheca art direction in Art_Direction/: the target look (soft stylised and its tiers), colour, light, glow, shapes, materials, characters and creatures, the look of VFX and UI, reference images, the look of each place and of each entity (scene, mobs, characters, props, player, items), what a model must have, selected concept pictures, reusable prompt pieces for image AI and how concept art is produced and recorded. Use for any rule about how something looks, for a new place, mob or prop that needs a look, and for any piece of prompt text."
---

# Art direction documents

Rules shared by all documents, boundaries between types, and the link check: [docs-routing](../docs-routing/SKILL.md). The index of these docs: [_Art_Map](../../../Art_Direction/_Art_Map.md).

## Structure

| Folder | Holds | Template |
| --- | --- | --- |
| `00_Basics/` | Rules for everything: one doc per subject, with its global prompt pieces; style test pictures in `_Concepts/` (`Style_Art_<NN>_<Name>`) | [Basics](templates/Basics.md) |
| `01_Shared/` | The look of what appears in every place: player, items, realm props | [Entities](templates/Entities.md) |
| `02_Locations/<Location ID>/` | One place: `<ID>_Scene.md`, then `<ID>_Mobs.md` or `<ID>_Characters.md`, and `<ID>_Props.md`; kept pictures in `_Concepts/` | [Scene](templates/Scene.md), [Entities](templates/Entities.md) |

- `<ID>` is the short location ID (`L01`); a place without one uses its folder name (`Void_Room`).
- An entity is described where it lives: a mob in its realm, a station in the workshop, what travels everywhere in `01_Shared/`. Its GDD entity doc links to that section and holds no look.
- A place may add a doc for one more job (`L00_Architecture.md`, `L00_Plan.md`); list it in `_Art_Map.md`.

## Rules

- **Short.** A basics doc stays under about 100 lines, an entity section under about 15. Cut something before adding something.
- **Checkable.** Every rule can be answered with yes or no on an asset or a picture. Write a value, a hex colour or a tier name, not an adjective.
- **The decision, not the debate.** No history of how a rule came about, and no image without a rule attached.
- **One rule, one place.** A place or entity doc never repeats a basics rule; it names what is particular to it.
- **Tiers first.** A rule about thickness, bevel or amount of detail names the tier it applies to (World, Set, Hand: [Style §2](../../../Art_Direction/00_Basics/Style.md#2-target-look)).
- **Sections** of a basics doc are numbered, so other docs can cite them (`Style §2`); `Prompt Pieces` and then `Open Questions` come last. Place and entity docs use named sections.
- **Prompt pieces** are the only prompt text in these docs. Each has a name in capitals, in bold code, followed by a `text` code block that can be pasted unchanged. Inside a piece, `<NAME>` stands for another piece and `<like this>` for a slot to fill. How pieces are joined: [Prompting §3](../../../Art_Direction/00_Basics/Prompting.md#3-building-a-prompt).

  | Prefix | Is | Lives in |
  | --- | --- | --- |
  | `STYLE`, `NEGATIVE`, `LIGHT_WORKSHOP`, `GLOW_`, `COMPOSITION`, `ARTISAN`, `IMP`, `VFX`, `UI` | Global pieces | `00_Basics/` |
  | `PLACE_<ID>`, `LIGHT_<ID>`, `SHOT_<ID>_<NN>` | A place, its light, one picture of it | `<ID>_Scene.md` |
  | `MOB_<NAME>`, `NODE_<NAME>`, `STATION_<NAME>`, or the thing's own name | One entity; the piece is its look, so the look is not written twice | Its section |

- **No full prompts and no prompt history** in a doc: a prompt is built from pieces, and the request behind a kept picture is logged in `_Concepts/prompts.json` ([Prompting §2](../../../Art_Direction/00_Basics/Prompting.md#2-recording-results)).
- **Nothing invented.** A look that no doc or picture gives is written as "not described yet", not made up.
- **References.** Screenshots go in `00_Basics/References/<Source>/`, prefixed per source (`AF_1.jpg`), each with a Take and Change entry in [References](../../../Art_Direction/00_Basics/References/References.md).

## Workflow

1. Read [Style](../../../Art_Direction/00_Basics/Style.md) and the whole doc you change.
2. New place: create its folder and Scene doc, add it to `_Art_Map.md`, and link the Scene doc from the location doc's Mood & Lighting in `GDD/`.
3. New or changed entity look: write its section, and link it from the entity doc's Art & Audio References in `GDD/`.
4. When a rule changes, change the prompt pieces that state it in the same change.
5. After renumbering a section or renaming a prompt piece, search all docs and skills for `§<n>` and the old name, and update them.
6. New or redone reference pictures: skill `image-reference-workflow` (in `.claude/skills/` of the Armotheca repository). It writes the prompt into `_Concepts/prompts.json`, generates outside the docs and places the approved picture here.
7. A change to the tier values, materials or a **Model must have** list affects models: tell the user which rules in `Guidelines/Modeling_Guidelines.md` and which existing models it touches.

## Checks

- Every `<NAME>` used inside a piece exists as a piece.
- Every image under Selected exists in the doc folder's `_Concepts/`, named `<ID>_Art_<NN>_<Name>`, and is listed as `kept` in that folder's `prompts.json`.
- Every reference image cited by ID (`GC_1`) exists in `Art_Direction/00_Basics/References/`.
- Every place and shared doc is listed in `_Art_Map.md`.
