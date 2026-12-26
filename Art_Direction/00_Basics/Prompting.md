# Prompting

> Who makes concept art of an entity or a place follows this, so that concepts are built from the same pieces and can be traced.
> **Map:** [_Art_Map](../_Art_Map.md) · **Look:** [Style](Style.md) · **References:** [References](References/References.md) · **Examples:** [Player](../01_Shared/Player.md), [L00_Scene](../02_Locations/L00_Workshop/L00_Scene.md)

## 1. Scope and Tools

- The goal is an image that best shows the entity or place as it should look in game. No pose, camera or framing is imposed.
- Reference sheets for modeling (a strict-front sheet in a T-pose or A-pose, isolated parts, side and back views) are made from the approved concept as a separate step.
- Tools:
  - Concept: `Gemini` app {Images (Nano Banana 3) -> Neon -> Thinking level Medium}. The thinking level falls back to Low in every new chat: set it each time. At High a long prompt can end without a picture (`the tool call limit was reached`).
  - Reference sheets: `Tripo3D` {Generate Image -> T-Pose -> Nano Banana Pro}, or the providers in `character-sheet-pipeline`.
- AI agents use these skills, in `.claude/skills/` of the Armotheca repository unless noted:
  - `image-reference-workflow`: the whole cycle, from the list of pictures needed to approved pictures here, with concept exploration and faithful edits of an accepted image; it calls `nano-banana-browser` (in `Sources/.claude/skills/`) or `fal-ai-generation` to generate.
  - `character-sheet-pipeline`: reference sheets for modeling from the approved concept, with `{CHARACTER_POSE}` set to T-pose or A-pose.
  - `multiview-sheet-pipeline` (in `Sources/.claude/skills/`): 2×2 turnaround sheets made from those references, split into four views (front, left, back, right) for Tripo3D Multi View.

## 2. Recording Results

- A kept image goes into the `_Concepts/` folder beside the doc that describes its subject, named `<ID>_Art_<NN>_<Name>` (`E_Player_Art_05_Male.webp`, `L00_Workshop_Art_09_Forge_Corner_at_Work.webp`). `<ID>` is the entity or location ID; numbers have two digits and are never reused. A newly kept image is saved as WebP at full size. Rejected variants are not kept in the docs.
- The doc shows a kept image under **Selected**, as an `<img>` capped at 400×400, with one line on what it is valid for. Docs hold no prompt history.
- The request behind every kept image is logged in the `prompts.json` of that `_Concepts/` folder: an array with one object per kept image, oldest first. A new prompt for an image replaces its object; prompts are not stacked, and an image that is deleted takes its object with it. `model` is the AI model, `kept` the file; `request_id` and any value the tool does not show are `null`. An image that was edited carries `edit_prompt` (the edits that led to it) and `reference_images`.
- The object is written before the first run, with `kept: []`, and completed when the image is approved; an image that is dropped takes its object with it. Runs, edits and stand-ins live only in `Sources/Generation/` ([Assets Naming › Sources folder](../../Guidelines/Assets_Naming.md#sources-folder)) and are deleted once the image is approved or dropped.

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
      "kept": ["E_Player_Art_01_Male.webp"]
    }
  ]
  ```

## 3. Building a Prompt

A prompt is short labelled sections in this order. Every art doc keeps its pieces as a name in capitals with a `text` block; inside a piece, `<NAME>` stands for another piece to paste in.

| # | Section | Holds | Pieces |
|---|---|---|---|
| 1 | Opener, no label | What the picture is and how it is rendered | First paragraph of [`STYLE` or `STYLE_ENTITY`](Style.md#6-prompt-pieces) |
| 2 | `FRAME.` | Camera height, lens, what fills which part of the frame, where the focus lies | Written by hand in the `SHOT_` piece |
| 3 | The place, named by what it is (`HALL.`, `FOREST.`) | What it is built of and what stands in it | `PLACE_<ID>`, the pieces of the building |
| 4 | One section per group of subjects (`FIGURES.`, `CREATURES.`, `COUNTER.`) | Who or what, how many, where, doing what | `ARTISAN`, `MOB_`, `NODE_`, `STATION_`, a prop's own piece |
| 5 | `LIGHT.` | Every source by name, with what it falls on; the air; then the mood in one sentence | `LIGHT_<ID>`, [`GLOW_<ELEMENT>`](Colour_and_Light.md#6-prompt-pieces), [`VFX`](VFX_and_UI.md#3-prompt-pieces) |
| 6 | `STYLE.` | Tiers and how each material catches light | Second paragraph of `STYLE` |
| 7 | Exclusions, then the aspect ratio | | [`NEGATIVE`](Style.md#6-prompt-pieces) |

A `SHOT_` piece is sections 2 to 5 of one picture, with their labels; it names the other pieces as `<NAME>`. An entity on a plain background needs only 1, 4 and 7. The realms' and the void room's shots are still single paragraphs: lay them out into sections 2 to 5 when building.

| Setting | Entity | Place |
|---|---|---|
| Aspect ratio | 3:4 (portrait, full body) | 16:9 |
| Resolution | 2K for exploration, highest available for the final pick | 2K |
| Variants | 4 per pass | 4 per prompt |
| Reference images | None | None; a blockout only where a shape must be fixed |

- **Text only, one new chat per prompt,** with no image attached and no saved style. A prompt is complete in itself; what it shares with other prompts, it shares through pieces. When a picture misses, change the wording and run it again. One detail that misses three times with the rest right is fixed as an edit of that picture, naming what must stay unchanged.
- **Paste pieces unchanged;** write only the frame, who does what and the key light by hand.
- **Count and place.** Write the number beside the noun, with `exactly` where it must hold. Place each thing by a region of the frame, or list things left to right.
- **Size by comparison:** a subject's size is given against the artisan or another thing in the frame. `small` is for counted parts (`small blocks`).
- **Say what is there.** "No X" is often ignored; it stays in a piece only as a recorded fix.
- **Describe light as behaviour, surfaces as material.** Words for painting (`painted`, `flat colours`, `gradients`, `simple shapes`, `comic`) turn the picture into a drawing.
- **At most three groups of subjects** in one picture, and a counter or shelf holds five things at most.
- Don't name a reference game in a prompt: describe what we take from it.
- A failure seen twice becomes a line in §4.

## 4. Common Failures and Fixes

Fixes for one entity or place are in its doc, under **Known Failures** ([Player](../01_Shared/Player.md#known-failures), [L00_Architecture](../02_Locations/L00_Workshop/L00_Architecture.md#known-failures)). For every picture:

- The picture comes out as a drawing or a painted illustration → paste `STYLE` unchanged as the opener and remove every painting word (§3).
- Figures look drawn in front of a modelled building → paste `ARTISAN` unchanged, and write no style sentence for figures alone.
- A big place or thing reads as a miniature, or a hall looks low → the cues of [Shapes and Materials §4](Shapes_and_Materials.md#4-space-and-composition), as counts (`more than forty courses high`, `five times the artisan's height`), with `deep focus, sharp from front to back`; show height by perspective (`low-angle wide shot with a 20mm lens`), not by moving the camera away.
- A light without a source appears, such as a sunlit window → name every source, say where it is (`out of frame behind the camera on the left`) and what it falls on.
- A subject of an earlier picture appears, or the model edits a kept picture instead of drawing a new scene → the first rule of §3; a blockout only to fix a shape.
- A new picture does not match an earlier one → name what differs (materials, colours, light, proportions) and run it again.
- Sigils or text come out as letters or garbled → `NEGATIVE` unchanged; at a distance, `too small to make out`; tell areas apart by colour.
