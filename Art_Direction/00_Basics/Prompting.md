# Prompting

> Who makes concept art of an entity or a place follows this, so that concepts are built from the same pieces and can be traced.
> **Map:** [_Art_Map](../_Art_Map.md) · **Look:** [Style](Style.md) · **References:** [References](References/References.md) · **Examples:** [Player](../01_Shared/Player.md), [L01_Scene](../02_Locations/L01_Verdant_Corruption/L01_Scene.md)

## 1. Scope and Tools

- The goal is an image that best shows the entity or place as it should look in game. No pose, camera or framing is imposed.
- Reference sheets for modeling (a strict-front sheet in a T-pose or A-pose, isolated parts, side and back views) are made from the approved concept as a separate step.
- Tools:
  - Concept: `Gemini` {Argon -> Medium}.
  - Reference sheets: `Tripo3D` {Generate Image -> T-Pose -> Nano Banana Pro}, or the providers in `character-sheet-pipeline`.
- AI agents use three skills, in `.claude/skills/` of the Armotheca repository unless noted:
  - `image-reference-workflow`: concept exploration and faithful edits of an accepted image.
  - `character-sheet-pipeline`: reference sheets for modeling from the approved concept, with `{CHARACTER_POSE}` set to T-pose or A-pose.
  - `multiview-sheet-pipeline` (in `Sources/.claude/skills/`): 2×2 turnaround sheets made from those references, split into four views (front, left, back, right) for Tripo3D Multi View.

## 2. Recording Results

- A kept image goes into the `Art/` folder beside the doc that describes its subject, named `<ID>_Art_<NN>_<Name>` (`E_Player_Art_01_Male.png`, `L00_Workshop_Art_06_Forge_Corner_at_Work.webp`). `<ID>` is the entity or location ID; numbers have two digits and are never reused. Rejected variants are not kept in the docs.
- The doc shows a kept image under **Selected**, as an `<img>` capped at 400×400, with one line on what it is valid for. Docs hold no prompt history.
- The request behind every kept image is logged in the `prompts.json` of that `Art/` folder: an array with one object per request, oldest first. `model` is the AI model, `kept` the files kept from that request; `request_id` and any value the tool does not show are `null`. An edit of an earlier image adds `edit_prompt` (only the prompt that changed it) and `reference_images`.
- Working folders in `Sources/` keep the same log for every request, kept or not ([Assets Naming › Sources folder](../../Guidelines/Assets_Naming.md#sources-folder)).

  ```json
  [
    {
      "name": "01 Male",
      "date_time": "2026-11-03T14:05:00+01:00",
      "request_id": "a1b2c3d4-...",
      "model": "Gemini 4 Argon",
      "prompt": "A mysterious hooded artisan...",
      "aspect_ratio": "3:4",
      "resolution": "2K",
      "num_images": 4,
      "kept": ["E_Player_Art_01_Male.png"]
    }
  ]
  ```

## 3. Building a Prompt

A prompt is plain paragraphs, joined from pieces in this order. Every art doc keeps its pieces as a name in capitals with a `text` block; inside a piece, `<NAME>` stands for another piece to paste in.

| # | Paragraph | Pieces |
|---|---|---|
| 1 | Style opener: the first paragraph of the style piece | [`STYLE` or `STYLE_ENTITY`](Style.md#6-prompt-pieces) |
| 2 | Subject: a `SHOT_` piece of a place, or the piece of one entity (`PLAYER`, `MOB_`, `NODE_`, `STATION_`) | The place's Scene doc; the entity's section |
| 3 | Place: what stands around the subject | `PLACE_<ID>` of the Scene doc, [`COMPOSITION`](Shapes_and_Materials.md#5-prompt-pieces) |
| 4 | Light and magic | `LIGHT_<ID>` of the Scene doc, [`GLOW_<ELEMENT>`](Colour_and_Light.md#6-prompt-pieces), [`VFX`](VFX_and_UI.md#3-prompt-pieces) |
| 5 | The rest of the style piece | `STYLE` or `STYLE_ENTITY` |
| 6 | Exclusions, then the aspect ratio | [`NEGATIVE`](Style.md#6-prompt-pieces) |

| Setting | Entity | Place |
|---|---|---|
| Aspect ratio | 3:4 (portrait, full body) | 16:9 |
| Resolution | 2K for exploration, highest available for the final pick | 2K |
| Variants | 4 per pass | 4 per prompt |
| Reference images | None | None; a blockout only where a shape must be fixed |

- Paste pieces unchanged; write only the subject and the place by hand.
- A prompt is text only and complete in itself; what it shares with other prompts, it shares through pieces. When a picture misses, change the wording and run the prompt again, instead of passing an earlier picture as a reference.
- Don't name a reference game in a prompt: describe what we take from it.
- Look at the 4 variants of one prompt before writing the next ones.
- A failure seen twice becomes a line in §4, or in `NEGATIVE` when it concerns every picture.

## 4. Common Failures and Fixes

Fixes for one entity or place are in its doc, under **Known Failures** ([Player](../01_Shared/Player.md#known-failures), [L00_Architecture](../02_Locations/L00_Workshop/L00_Architecture.md#known-failures)). For every picture:

- "No X" is often ignored → describe what should be there instead.
- Given a kept picture as the reference image, the model edits that picture instead of drawing a new scene → pass no kept pictures; use a blockout to fix a shape.
- A new picture does not match an earlier one → name what differs (materials, colours, light, proportions) in the prompt and run it again.
- The whole picture comes out as a painted illustration, the building as stylised as the props → the word "stylized" in the opening line pulls everything that way; open with the rendered scene and its near-realistic architecture, as `STYLE` does.
- A place shrinks or a figure turns squat → give sizes by comparison (`five times the artisan's height`), and avoid "small" for anything that is not.
- Text in a picture comes out garbled → ask for no text, and tell areas apart by colour.
