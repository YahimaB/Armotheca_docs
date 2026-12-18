# 3D Modeling Guidelines

> Who makes a 3D model for *Armotheca* follows this, so that every model matches the same style, complexity and technical budget.
> **Visual references:** `Art_Direction/References/` (see §2) · **Concept art:** [Concept Art Workflow](Art_Direction/Concept_Art_Workflow.md) · **Names, folders and delivery:** [Assets Naming](Assets_Naming.md) · **Game context:** [Vision](../GDD/00_Overview/Vision.md) · **Tech stack:** [Technical Overview](../Technical_Design/Technical_Overview.md)

**Contents:** [1. Target Look in One Paragraph](#1-target-look-in-one-paragraph) · [2. Reference Breakdown](#2-reference-breakdown) · [3. Shape Language](#3-shape-language) · [4. Polygon and Rig Budgets](#4-polygon-and-rig-budgets) · [5. LODs](#5-lods) · [6. Textures & Materials](#6-textures--materials) · [7. Scale, Pivots & Export](#7-scale-pivots--export) · [8. Parts, States and Effects](#8-parts-states-and-effects) · [9. Delivery Checklist](#9-delivery-checklist) · [10. Open Questions](#10-open-questions)

---

## 1. Target Look in One Paragraph

**Stylized, chunky, hand-crafted PBR.** Shapes are simplified and slightly exaggerated (thick planks, oversized rivets, heavy bevels), surfaces carry soft hand-painted color variation instead of photo noise, and lighting does the heavy lifting. No outlines, no cel shading. Everyday materials (stone, wood, iron, glass) stay muted; **magic is the only thing allowed to be saturated and glowing** (runes, cores, portals, potions). The workshop is an ancient six-sided stone hall under a glass dome, floating in the void and lit by a warm golden side and a cool violet side ([L00_Workshop](../GDD/04_Locations/L00_Workshop/L00_Workshop.md)); the realms behind the Magic Doors are darker and moodier, lit by strong colored accents.

---

## 2. Reference Breakdown

Two shipped games define the target. Use them for **complexity and style**, not for copying designs.

| Reference | Use it for | Do not take |
|---|---|---|
| **Alchemy Factory** | Props, workstations, foliage, the portal frame, warm wood against cool shadow | HUD/UI style (ours is set in [Visual Style](Art_Direction/Visual_Style.md)); its timber-and-plaster architecture, since our workshop is stone and glass |
| **Goblin Cleanup** | Realm (dungeon) environments and the Gothic stone of the workshop hall, dark mood lighting, magical devices, creature/mob tone, character readability | First-person hands, gore decals, specific character costume designs |

### Per-image notes

| Image | What to study |
|---|---|
| [AF_1](Art_Direction/References/Alchemy_Factory/AF_1.jpg) | Prop simplicity in a large interior: props stay simple; detail lives in silhouette and bevels. Its timber frame, plaster walls and herringbone floor no longer match our workshop, which is stone under a glass dome. |
| [AF_2](Art_Direction/References/Alchemy_Factory/AF_2.jpg) | Foliage complexity: simple leaf shapes, berry clusters as a few spheres. Stone border blocks are chunky, irregular and heavily beveled — the target for all stone. |
| [AF_3](Art_Direction/References/Alchemy_Factory/AF_3.jpg) | Mechanical props: pipes, stone planters, glowing flasks used as emissive accents. Shows how repeated props must stay cheap because they are instanced many times. |
| [AF_4](Art_Direction/References/Alchemy_Factory/AF_4.jpg) | **Magic Door reference.** Stone arch with iron bands and glowing runes, ornament carved into a single panel, portal surface handled by VFX. Also: roof tiles and town buildings for silhouette density. |
| [AF_5](Art_Direction/References/Alchemy_Factory/AF_5.jpg) | **The prop detail benchmark.** Barrels, mugs and crate: thick staves, iron bands with oversized rivets, brass tap, rope. Every edge beveled; wood grain lives in the normal map and albedo, not in geometry. |
| [GC_1](Art_Direction/References/Goblin_Cleanup/GC_1.jpg) | Character readability: strong color blocking per character, clear silhouettes at distance. Hero magical device (gold rings + glowing orb) as the visual centerpiece of a room. |
| [GC_2](Art_Direction/References/Goblin_Cleanup/GC_2.jpg) | Prop density in an interior hub: clutter that reads as lived-in without hurting readability; emissive candles as light accents. |
| [GC_3](Art_Direction/References/Goblin_Cleanup/GC_3.png) | **Realm environment reference, and the stone of the workshop hall.** Gothic stone corridors, chunky blocks, cracks in the normal map, teal/orange accent lighting, coffins and skeletons as themed set dressing. |
| [GC_4](Art_Direction/References/Goblin_Cleanup/GC_4.png) | **Mob tone reference.** The mimic chest: exaggerated, slightly comedic creature design built from a recognizable object. Modular stone walls and arches. |

---

## 3. Shape Language

1. **Silhouette first.** Every model must be recognizable as a flat black shape, and by its colour blocking, from the gameplay camera (third person, roughly 4–8 m away).
2. **Chunky proportions.** Make things 20–40% thicker than real life: planks, beams, iron bands, handles, rims. Thin parts disappear at gameplay distance.
3. **No sharp edges.** Every hard edge gets a visible bevel/chamfer. Rule of thumb: bevel width ≈ 5–10% of the smaller dimension of the part (a 10 cm beam gets a 0.5–1 cm chamfer, 1–2 segments).
4. **Hand-made imperfection.** Slight warps, uneven plank lengths, stones that are not perfect boxes, edges that lean a few degrees. Avoid CAD-perfect symmetry on environment and props (weapons and stations may be more regular).
5. **Oversized key details.** Rivets, bolts, hinges, knots and runes are larger and fewer than in reality.
6. **Simplify the rest.** If a detail does not change the silhouette, it belongs in the normal map or the albedo, not in geometry.

### What goes where

| Detail | Geometry | Normal map | Albedo paint |
|---|---|---|---|
| Overall form, bevels, large ornaments | ✅ | | |
| Rivets / bolts on hero objects and workstations | ✅ | | |
| Rivets / bolts on small or repeated props | | ✅ | |
| Wood grain, plank seams on one surface, stone chips, cracks | | ✅ | ✅ (soft) |
| Wear, dirt, edge highlights, color variation | | | ✅ |
| Runes and magical glyphs | ✅ or ✅ normal | | ✅ + emission mask |

---

## 4. Polygon and Rig Budgets

Triangle counts are for the final in-engine mesh (triangulated), LOD0. These are **initial targets**; they will be confirmed by a performance test in Phase 1 against the [target specifications](../Technical_Design/Technical_Overview.md#2-target-specifications).

| Category | Examples | LOD0 triangles |
|---|---|---|
| **Player character** (body + clothes + hair) | The 4 playable artisans | 20,000 – 30,000 |
| **Minor mob** | Bramble Stalker, Void Slime | 5,000 – 10,000 |
| **Elemental beast** | Fire Salamander, Frost Wraith | 10,000 – 18,000 |
| **Apex Guardian** | Frost Wyrm, Verdant Elder | 30,000 – 50,000 |
| **Weapon component** | Hilt, Blade, Short/Long Shaft, Core | 500 – 1,500 each |
| **Small prop / carried item** | Ore chunk, ingot, mug, bottle, letter, tools | 200 – 1,200 |
| **Medium prop** | Barrel, crate, bucket, chair, sack | 800 – 3,000 |
| **Large prop / furniture** | Shelf, table, counter, wardrobe | 2,000 – 6,000 |
| **Workstation** (hero, interactive) | Forge + bellows, anvil, lathe, assembly bench, extractor | 6,000 – 15,000 |
| **Magic Door** (frame) | Threshold of Portals doors, realm Exit Portal | 8,000 – 15,000 |
| **Great Crucible** (endgame centerpiece) | Uber-Weapon forge | 20,000 – 35,000 |
| **Resource node** (per state) | Ore vein, arcane tree, crystal cluster | 2,000 – 6,000 |
| **Modular architecture piece** | Wall 2 m / 4 m, floor tile, beam, arch, pillar, dome rib, glass panel | 300 – 2,500 |
| **Foliage** | Grass clump / bush / tree | 50 – 300 / 1,000 – 4,000 / 5,000 – 12,000 |

Scene budgets per platform: Technical Overview §2.

### Rig budgets

| Category | Rig | Bones (excluding face) | Bone influences per vertex |
|---|---|---|---|
| Player character | Unity Humanoid-compatible (shared animations) | ≤ 75 | ≤ 4 |
| Minor mob, elemental beast | Generic allowed | ≤ 75 | ≤ 4 |
| Apex Guardian | Generic allowed | ≤ 120, agreed per guardian | ≤ 4 |

---

## 5. LODs

| Category | LOD0 | LOD1 | LOD2 | Cull |
|---|---|---|---|---|
| Characters, mobs, Apex Guardians | 100% | 50% | 25% | ~3% screen size |
| Workstations, doors, large props | 100% | 50% | 25% | ~2% |
| Medium props, nodes, architecture pieces | 100% | 50% | — | ~2% |
| Small props, weapon components | 100% | — | — | ~1% |

- LODs must keep the silhouette; remove bevels and interior loops first.
- Name LOD meshes per [Assets Naming §4](Assets_Naming.md#4-asset-prefixes) so Unity builds the LOD Group automatically.

---

## 6. Textures & Materials

Materials use the standard URP Lit shader ([Technical Overview §1](../Technical_Design/Technical_Overview.md#1-technology-stack-decided)).

### Texel density

| Asset type | Texel density |
|---|---|
| Environment, architecture, props, workstations | 512 px/m (5.12 px/cm) |
| Player characters, mobs | 1024 px/m |
| Weapon components and carried items (seen up close in hands and on the bench) | 1024 px/m |

### Texture sets

Unity receives up to four textures per material:

| Map | Content | Colour space |
|---|---|---|
| Base Color | Hand-painted albedo, soft gradients, subtle edge wear. No baked hard shadows. | sRGB |
| Normal | OpenGL format (Y+), as Unity expects | Linear (imported as Normal map) |
| Metallic / AO / Smoothness | The three grayscale maps packed into one texture (see below) | Linear |
| Emission (only when needed) | Runes, cores, flasks, portals | sRGB |

Channel packing:

| Map | R | G | B | A |
|---|---|---|---|---|
| Base Color | Red | Green | Blue | Opacity, only for cutout or transparent materials |
| Normal | X | Y (Y+) | Z | — |
| Metallic / AO / Smoothness | Metallic | Ambient Occlusion | — | Smoothness |
| Emission | Red | Green | Blue | — |

- The packed texture goes into both the Metallic and the Occlusion slot of the URP Lit material: URP reads metallic from R, smoothness from A and occlusion from G.
- Maps from generators and bakers often come in another convention. Before packing, Smoothness = 1 − Roughness; a DirectX (Y−) normal map gets its green channel inverted.
- `Sources/<ID>/Results/` keeps the separate Metallic, AO and Smoothness or Roughness maps next to the packed texture, so it can be repacked.

File suffixes: Assets Naming §4.

### Resolutions

| Asset | Max texture size |
|---|---|
| Small prop | 512 |
| Medium prop, weapon component | 1024 |
| Large prop, workstation, door, node | 2048 |
| Character / mob | 2048 (body) + 1024 (head/face if separate) |
| Apex Guardian | 2 × 2048 |
| Tileable / trim sheet | 1024 – 2048 |

### Materials and reuse

- **Max 2 materials per prop/workstation, 3 per character.**
- **Exception, composite characters:** a character assembled from separate parts (garments, gear, hands, boots as their own meshes, e.g. [E_Player](../GDD/03_Entities/Player/E_Player/E_Player.md)) may have **one material per part**, beyond 3. Each part has its own 0-1 UV in the first channel (UV0) and its own texture set; the texel density above still applies to each part.
- Use **shared trim sheets and tileables** for stone blocks, iron bands, wood planks, leaded glass panes and roof tiles (as in AF_5 and GC_3). Unique textures are for hero objects only.
- Static environment meshes need a **second UV channel (UV1) for lightmaps**: non-overlapping, ~8 px padding at 1024.

### Palette rules

- **Mundane materials:** muted (blue-grey stone, honey/grey wood, blue-grey iron, bronze). Smoothness mostly low (matte look); worn floor stone may carry a soft sheen.
- **Glass:** the workshop dome is translucent and faintly lilac. Transparent materials are costly, so the dome is mostly opaque frame and leading with few large panes, and the sky behind it can be painted rather than seen through.
- **Magic and elements:** the only saturated colors, always with emission, in the [element colours](Art_Direction/Visual_Style.md#1-element-colours).

---

## 7. Scale, Pivots & Export

- **Units:** 1 unit = 1 m. Model at real scale, then apply the chunky exaggeration from §3.
- **Reference heights:** player character ~1.8 m; workstation working surface 0.9–1.0 m (waist height, so items on it stay visible); doorways at least 1.4 m wide × 2.4 m tall (players carry items and pass side by side).
- **Pivots:**
  - Props and furniture: bottom center.
  - Doors and portals: bottom center of the threshold.
  - Attachable parts (weapon components): at the connection point.
  - Carried items: at the grip point.
- **Export:** FBX, Y-up in Unity, transforms applied (scale 1, rotation 0), triangulated or with clean quads; no n-gons, no zero-area faces, no flipped normals.
- **Smoothing:** use hard edges at UV seams and weighted/custom normals on beveled hard-surface parts so bevels shade cleanly with few segments.

---

## 8. Parts, States and Effects

The principles that the Art docs of entities and groups build on (e.g. [_Workstations_Art](../GDD/03_Entities/Props/Workstations/_Workstations_Art.md), [_Components_Art](../GDD/03_Entities/Items/Components/_Components_Art.md)).

- **Attachment and interaction points** are named empties in the model, never offsets in code.
- **Moving parts** are separate objects, each with its own pivot, so they can be animated.
- **Visual states** of one asset (intact, broken, open) share one pivot; damage that VFX can show is not modelled.
- **Gameplay effects** (quality glow, portal surfaces, element auras) are VFX or shader work, not geometry. Leave room and emission masks for them.

---

## 9. Delivery Checklist

- [ ] Triangle count within the category budget (§4)
- [ ] Silhouette readable from 4–8 m; bevels on all hard edges
- [ ] LODs present and named per §5
- [ ] Texel density within ±20% of target (§6); maps named with correct suffixes
- [ ] ≤ 2 materials (≤ 3 for characters, one per part for composite characters, §6); trim sheets used where possible
- [ ] UV1 lightmap channel for static environment meshes
- [ ] Real-world scale, pivot per §7, transforms applied
- [ ] Rig within the budget (§4)
- [ ] Requirements of the entity's and its group's Art docs met (sockets, moving parts, states)
- [ ] Turntable render + one in-engine screenshot next to a reference image

---

## 10. Open Questions

- Camera: final third-person distance and angle affect detail budgets; revisit §3–§4 once the camera is locked in the prototype.
- Character style: closer to Alchemy Factory's semi-realistic people or Goblin Cleanup's more cartoony proportions? Lock this with a character style test.
- Workshop concept art now uses a photorealistic matte-painting style ([L00 prompts](Art_Direction/04_Locations/L00_Workshop/L00_Workshop_Prompts.md)), and the chunky look of §1 and §3 made those pictures read as toys. Does the in-game environment stay chunky, or move towards stylized realism? See [Visual Style §16](Art_Direction/Visual_Style.md#16-open-questions).
