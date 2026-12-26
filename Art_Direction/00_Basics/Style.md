# Style

> Who designs, models, lights or prompts anything in *Armotheca* starts here, so that every picture and asset aims at the same look.
> **Map:** [_Art_Map](../_Art_Map.md) · **References:** [References](References/References.md) · **Prompts:** [Prompting](Prompting.md) · **Game context:** [Vision](../../GDD/00_Overview/Vision.md)

## 1. The Idea

**An ancient workshop at the edge of an impossible night: believable craft, lit by something you can't explain.**

What people made is honest: stone, oak, iron, rope. What they did not make is wonder: light without a lamp, doors without a room behind them. We never decorate the ordinary to make it magical; we put magic beside it.

## 2. Target Look

**Soft stylised:** simple sculpted shapes with clean surfaces, in physically based light. No outlines, no cel shading, no fine surface texture, not a photograph.

**Surfaces are clean on everything; shapes get chunkier with what hands touch.** Every asset belongs to one art tier:

| Art tier | What | Thicker than real | Bevel, of the part's smaller side | Detail |
|---|---|---|---|---|
| **World** | Sky, void, terrain, rock, water, fog, walls, floors, pillars, the dome | 0–10% | 1–3%, crisp | Small and many: blocks, panes, courses |
| **Set** | Furniture, large props, doors and portal frames, trees | 10–15% | 3–5% | Few and large |
| **Hand** | Tools, workstations, items, weapons, resource nodes, creatures, artisans | 15–20% | 5–8%, rounded | Fewest; key details oversized |

Surface and light are the same on every tier: [Shapes and Materials §2](Shapes_and_Materials.md#2-surface), [Colour and Light §4](Colour_and_Light.md#4-light).

A crisp wall of small blocks behind a chunky anvil is right. A chunky wall reads as a toy; a thin anvil disappears.

## 3. Pillars

| Pillar | Means | Rules out |
|---|---|---|
| **Magical** | Magic is a light source with an origin you can point at: a rune, a core, a seam, a flask, a portal. It tints what is around it | Glow painted on as a pattern; glowing trims on every edge |
| **Mystic** | Something is always withheld: doors ajar, fog over the far wall, runes nobody can read, faces hidden in hoods | A hall that shows everything at the door; explained symbols; readable letters |
| **Spectacular** | One great thing per place, made by scale and contrast: a small figure before a huge shape | Ten medium effects at once; spectacle in corridors |

## 4. Do and Don't

| Do | Don't |
|---|---|
| One glowing core on a plain oak bench | Glowing trims on every edge |
| Oak with a few long grain grooves | Fine grain, pores or photo noise; unlit flat fills |
| A crisp wall of small blocks behind a chunky forge | Rounded, chunky architecture; the same thickness on everything |
| Violet-blue shadows | Black or grey shadows |
| A single huge ring behind a small figure | Ten medium effects at once |
| Runes cut deep, lit from inside | Runes as flat decals |
| Creatures with one clear idea | Spikes, skulls and gore |
| Old, hand-made devices | Screens, cables, neon signs, plastic |

## 5. Review Checklist

- [ ] I can say in five words what this place or object is
- [ ] Each asset sits in one tier, and its thickness, bevel and detail match it
- [ ] No surface shows pores, fibres, weave or noise (linen canvas keeps its coarse weave), and no form is edged by a drawn line
- [ ] Each pillar has something in the picture that earns it
- [ ] In black and white it still reads, and the eye goes where it should
- [ ] A warm and a cool side; shadows have a colour
- [ ] Glow covers about a tenth of the frame, with one Thunder at most ([Colour and Light §5](Colour_and_Light.md#5-glow-budget))
- [ ] Hand-tier shapes stand next to [AF_5](References/Alchemy_Factory/AF_5.jpg), mood next to [GC_3](References/Goblin_Cleanup/GC_3.png), without looking foreign

## 6. Prompt Pieces

**`STYLE`**: the look of a scene. Goes into every prompt of a place: its first paragraph opens the prompt, its second is the `STYLE` section after the light.

```text
A cinematic frame from a stylised 3D fantasy game, rendered in a real-time 3D engine with physically based materials and light. Everything in the frame is solid 3D geometry lit by real light: soft shadows that darken where things touch, shading in every crease, colour bouncing from one surface onto the next, light glowing through thin leaves and cloth edges, soft highlights on smooth things, seen through a real camera lens. The models are those of a stylised game: sculpted forms with smooth, clean surfaces and almost no fine texture.

Rendered, not drawn: forms are separated by light and shadow. Creatures, characters and things that hands touch are thick and rounded, with oversized key details. Terrain, rock and buildings keep real proportions, thin crisp edges and their full size, with small, dense detail. Furniture, doors and trees are a little thicker, with a few large details. Stone, iron and cloth are matte; wood and leather are satin; only polished metal and glass are glossy. Everyday materials are calm in colour; only magic and fire are saturated, and they light their surroundings.
```

**`STYLE_ENTITY`**: the look of one object or character on a plain background.

```text
A stylised 3D game asset, rendered in a 3D engine with physically based materials and soft studio light: solid sculpted geometry with soft contact shadows and soft highlights. Thick, rounded, hand-crafted shapes, about 15% thicker than in real life, with a few oversized key details and smooth, clean surfaces with almost no fine texture. Calm colours; only magic is saturated and emits light. Plain neutral grey background, whole subject in frame.
```

**`NEGATIVE`**: closes every prompt.

```text
Sigils are separate rings, dots and short strokes, never letters. No outlines, no brush strokes, no flat colour fills, no cel shading; not a 2D illustration and not a photograph. No interface, no text, no labels, no watermark, no logos, no frame or border.
```
