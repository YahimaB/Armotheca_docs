# Style

> Who designs, models, lights or prompts anything in *Armotheca* starts here, so that every picture and asset aims at the same look.
> **Map:** [_Art_Map](../_Art_Map.md) · **References:** [References](References/References.md) · **Prompts:** [Prompting](Prompting.md) · **Game context:** [Vision](../../GDD/00_Overview/Vision.md)

## 1. The Idea

**An ancient workshop at the edge of an impossible night: believable craft, lit by something you can't explain.**

What people made is honest: stone, oak, iron, rope. What they did not make is wonder: light without a lamp, doors without a room behind them. We never decorate the ordinary to make it magical; we put magic beside it.

## 2. Target Look

**Stylised realism:** simplified, hand-crafted shapes with realistic materials and light. No outlines, no cel shading, not a photograph.

**Realism rises with size and distance; stylisation rises with what hands touch.** Every asset belongs to one art tier:

| Art tier | What | Thicker than real | Bevel, of the part's smaller side | Surface |
|---|---|---|---|---|
| **World** | Sky, void, terrain, rock, water, fog, walls, floors, pillars, the dome | 0–10% | 1–3%, worn not rounded | Near-realistic: pores, weathering, true reflections |
| **Set** | Furniture, large props, doors and portal frames, trees | 10–15% | 3–5% | Real grain and roughness, simplified |
| **Hand** | Tools, workstations, items, weapons, resource nodes, creatures, artisans | 15–20% | 5–8% | Fewest details; key details oversized |

A realistic wall behind a chunky anvil is right. A chunky wall, or a thin realistic anvil, is wrong.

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
| Oak with clear, simplified grain | Flat painted planks, or scanned photo noise |
| A near-realistic stone wall behind a chunky forge | The same thickness and detail on everything |
| Violet-blue shadows | Black or grey shadows |
| A single huge ring behind a small figure | Ten medium effects at once |
| Runes cut deep, lit from inside | Runes as flat decals |
| Creatures with one clear idea | Spikes, skulls and gore |
| Old, hand-made devices | Screens, cables, neon signs, plastic |

## 5. Review Checklist

- [ ] I can say in five words what this place or object is
- [ ] Each asset sits in one tier, and its thickness, bevel and surface match it
- [ ] Each pillar has something in the picture that earns it
- [ ] In black and white it still reads, and the eye goes where it should
- [ ] A warm and a cool side; shadows have a colour
- [ ] Glow covers about a tenth of the frame, with one Thunder at most ([Colour and Light §5](Colour_and_Light.md#5-glow-budget))
- [ ] Hand-tier shapes stand next to [AF_5](References/Alchemy_Factory/AF_5.jpg), mood next to [GC_3](References/Goblin_Cleanup/GC_3.png), without looking foreign

## 6. Prompt Pieces

**`STYLE`**: the look of a scene. Goes into every prompt of a place: its first paragraph opens the prompt, its second follows the light.

```text
A real-time 3D game render with physically based materials and light, like a screenshot from a modern high-end fantasy game: near-realistic architecture and landscape, and in front of them props and characters with simplified, chunkier hand-crafted shapes in the same realistic materials. It is a rendered 3D scene, not a painting or an illustration.

Realism rises with size. Sky, terrain, rock and architecture are near-realistic, in real proportions: stone with real pores, soot, weathering and chipped corners, wood with real grain, glass with true reflections. Things that hands touch (tools, workstations, items, barrels, crates) are more stylized: about 15% thicker than in real life, with clearly bevelled, worn edges, slightly oversized rivets and iron bands, and simplified but real wood grain and metal roughness. The contrast is deliberate: near-realistic surroundings stand behind chunky props. Characters and creatures are stylized, with clean shapes and realistic cloth, leather, hide or bark. Every surface shows the fine detail of its real material: pores in stone, fibres in wood, scratches in iron, weave in cloth. Physically based light with soft shadows, volumetric haze, moderate bloom. Everyday materials are muted; only magic and fire are saturated, and they light their surroundings.
```

**`STYLE_ENTITY`**: the look of one object or character on a plain background.

```text
Stylized-realism 3D game asset render: clean, slightly chunky hand-crafted shapes, about 15% thicker than in real life, with bevelled, worn edges and a few oversized key details, in realistic materials with simplified but real grain, weave and roughness. Muted colours; only magic is saturated and emits light. Soft, even studio light, plain neutral grey background, whole subject in frame.
```

**`NEGATIVE`**: closes every prompt.

```text
Sigils are simple circles, dots and strokes, never letters. No photo noise, no outlines, no cel shading; not a cartoon, not a hand-painted illustration and not a photograph. No interface, no text, no labels, no watermark, no logos, no frame or border.
```
