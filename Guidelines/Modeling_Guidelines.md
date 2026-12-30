# 3D Modeling Guidelines

> Who makes a 3D model for *Armotheca* follows this, so that every model matches the same style, complexity and technical budget.
> **Look:** [Style](../Art_Direction/00_Basics/Style.md) · **Shapes and surfaces:** [Shapes and Materials](../Art_Direction/00_Basics/Shapes_and_Materials.md) · **Concept art:** [Prompting](../Art_Direction/00_Basics/Prompting.md) · **Names, folders and delivery:** [Assets Naming](Assets_Naming.md) · **Game context:** [Vision](../GDD/00_Overview/Vision.md) · **Tech stack:** [Technical Overview](../Technical_Design/Technical_Overview.md)

**Contents:** [1. Target Look](#1-target-look) · [2. References](#2-references) · [3. Where Detail Goes](#3-where-detail-goes) · [4. Polygon and Rig Budgets](#4-polygon-and-rig-budgets) · [5. LODs](#5-lods) · [6. Textures & Materials](#6-textures--materials) · [7. Scale, Pivots & Export](#7-scale-pivots--export) · [8. Parts, States and Effects](#8-parts-states-and-effects) · [9. Delivery Checklist](#9-delivery-checklist) · [10. Open Questions](#10-open-questions)

---

## 1. Target Look

Soft stylised: simple sculpted shapes with clean surfaces, in physically based light. Before modelling, find the asset's tier (World, Set or Hand) in [Style §2](../Art_Direction/00_Basics/Style.md#2-target-look): it sets how much thicker than real the asset is, how wide its bevels are and how much detail it carries. Surfaces are clean on every tier. Shape and surface rules: [Shapes and Materials](../Art_Direction/00_Basics/Shapes_and_Materials.md).

---

## 2. References

What to take from each reference image: [References](../Art_Direction/00_Basics/References/References.md). Images are cited by ID (`AF_5`, `GC_3`).

---

## 3. Where Detail Goes

If a detail does not change the silhouette, it belongs in the normal map or the albedo, not in geometry.

| Detail | Geometry | Normal map | Albedo |
|---|---|---|---|
| Overall form, bevels, large ornaments | ✅ | | |
| Rivets / bolts on hero objects and workstations | ✅ | | |
| Thickness of hems, straps and boot tops; broad folds of cloth | ✅ | | |
| Rivets / bolts on small or repeated props | | ✅ | |
| A material's few marks: grain grooves, plank seams on one surface, cracks, chips, dents | | ✅ | ✅ |
| Lighter worn edges, tone from part to part, dirt | | | ✅ |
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
| Weapon components and carried items (seen up close on the bench, on a station and on the floor) | 1024 px/m |

### Texture sets

Unity receives up to four textures per material:

| Map | Content | Colour space |
|---|---|---|
| Base Color | The clean surface of [Shapes and Materials §2](../Art_Direction/00_Basics/Shapes_and_Materials.md#2-surface), with lighter worn edges. No baked hard shadows. | sRGB |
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
- **Glass:** transparent materials are costly, so the workshop dome is mostly opaque frame and leading, its many small panes share one glass material, and the sky behind it can be painted rather than seen through.
- Colours and smoothness per material: [Shapes and Materials §3](../Art_Direction/00_Basics/Shapes_and_Materials.md#3-materials). Emission colours: [element colours](../Art_Direction/00_Basics/Colour_and_Light.md#3-element-colours).

### Material families

One structure in several kinds, such as oak, birch and pine planks. Different layings of one stone, such as coursed wall blocks and floor flagstones, are separate materials: each has its own graph, and what they have in common (grain, noise, colour) lies in a shared module.

| What differs | Where it is set |
|---|---|
| Structure: grain grooves, knots, plank layout | A preset of the family's one MaterialCraft graph, baked to that kind's texture set |
| Tint, smoothness, wear, dirt within a kind | A Material Variant in Unity |
| Several kinds on one mesh | One trim sheet with a row per kind; each plank's UVs lie on its row |

- **One graph per family, not per kind.** A new kind is a new preset.
- **No structure in shaders.** Unity never generates grain or knots; it only adjusts what the table gives it.
- **Mixed kinds stay one material** on props and set pieces. A slot per kind breaks the limits above. Use a texture array only when the kinds no longer fit one sheet.
- **Tiling architecture is the exception.** A wall or floor that repeats one tile over metres keeps its own material and slot: a shared sheet would cut its sharpness.
- A new kind first gets its row in [Shapes and Materials §3](../Art_Direction/00_Basics/Shapes_and_Materials.md#3-materials).

---

## 7. Scale, Pivots & Export

- **Units:** 1 unit = 1 m. Model at real scale, then add the extra thickness of the asset's tier (§1).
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

The principles that the **Model must have** lists of the art docs build on (e.g. [L00_Props › Workstations](../Art_Direction/02_Locations/L00_Workshop/L00_Props.md#workstations), [Items › Weapon Components](../Art_Direction/01_Shared/Items.md#weapon-components)).

- **Attachment and interaction points** are named empties in the model, never offsets in code.
- **Moving parts** are separate objects, each with its own pivot, so they can be animated.
- **Visual states** of one asset (intact, broken, open) share one pivot; damage that VFX can show is not modelled.
- **Gameplay effects** (quality glow, portal surfaces, element auras) are VFX or shader work, not geometry. Leave room and emission masks for them.

---

## 9. Delivery Checklist

- [ ] Triangle count within the category budget (§4)
- [ ] Silhouette readable from 4–8 m; thickness and bevels match the asset's tier (§1)
- [ ] LODs present and named per §5
- [ ] Texel density within ±20% of target (§6); maps named with correct suffixes
- [ ] Surfaces are clean: no pores, fibres, weave or noise in Base Color or Normal (linen canvas keeps its coarse weave); smoothness within [Shapes and Materials §3](../Art_Direction/00_Basics/Shapes_and_Materials.md#3-materials)
- [ ] ≤ 2 materials (≤ 3 for characters, one per part for composite characters, §6); trim sheets used where possible
- [ ] UV1 lightmap channel for static environment meshes
- [ ] Real-world scale, pivot per §7, transforms applied
- [ ] Rig within the budget (§4)
- [ ] The **Model must have** lists of the entity and its group in `Art_Direction/` are met (sockets, moving parts, states)
- [ ] Turntable render + one in-engine screenshot next to a reference image

---

## 10. Open Questions

- Camera: final third-person distance and angle affect detail budgets; revisit §4 and the tier values of [Style §2](../Art_Direction/00_Basics/Style.md#2-target-look) once the camera is locked in the prototype.
- Composite characters (§6): does the 2048 for a character's body apply to each part or to all parts together?
- Material families (§6) are untested. Confirm them on the first wood family.
- Surfaces are now clean on every tier ([Style §2](../Art_Direction/00_Basics/Style.md#2-target-look)). Can the texture sizes of §6 drop a step for Hand and Set tier? World tier carries small, dense detail and may not. Test on the first rebuilt material.
- Not yet at the look of Style §2: the workshop's materials ([Built Materials](../Art_Direction/02_Locations/L00_Workshop/L00_Architecture.md#built-materials)) and the Player model, rigged at six heads with a slimmer build and baked cloth detail ([Player](../Art_Direction/01_Shared/Player.md#model-must-have)).
- The workshop's models (2026-12) were built look first, on the user's decision: the forge has about 40,000 triangles against 15,000, pillar and forge use three 2048 sets, several small props 1024, no LODs and no lightmap UVs. Decide after the first performance test whether §4 to §6 are raised to these values or the models get LODs and smaller textures.
