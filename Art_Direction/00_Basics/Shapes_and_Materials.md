# Shapes and Materials

> Who shapes, textures or composes anything in *Armotheca* follows this, so that every asset has the right weight, surface and place in the frame.
> **Map:** [_Art_Map](../_Art_Map.md) · **Look and tiers:** [Style §2](Style.md#2-target-look) · **Colours:** [Colour and Light](Colour_and_Light.md) · **Budgets and export:** [3D Modeling Guidelines](../../Guidelines/Modeling_Guidelines.md)

## 1. Shape

1. **Silhouette first.** Every asset is recognisable as a flat black shape from the gameplay camera, third person at 4–8 m.
2. **Thickness and bevel by tier** ([Style §2](Style.md#2-target-look)). Thin parts of Hand-tier assets disappear at gameplay distance, so they get the most extra thickness.
3. **No razor edges.** Every hard edge has a bevel as wide as its tier asks.
4. **Hand-made imperfection.** Uneven plank lengths, stones that are not perfect boxes, craft that leans a few degrees. Weapons and stations may be more regular.
5. **Oversized key details, Hand tier only.** Rivets, bolts, hinges and knots are larger and fewer than in reality. World and Set tiers keep them at real size.
6. **Two families of shape.** Posts, planks and wedges are craft. Arches, rings and spirals are magic, and magic is perfectly round. Where they meet is a hero object: a brass ring in an oak frame.

## 2. Surface

- **Clean, with a few marks.** A flat tone with a gentle gradient and a few large marks of its material: cracks and chips in stone, long grooves in wood, dents in iron, broad folds in cloth. No pores, fibres, weave or noise; the one exception is the coarse weave of linen canvas (§3). Which marks are geometry: [3D Modeling Guidelines §3](../../Guidelines/Modeling_Guidelines.md#3-where-detail-goes).
- **Told by finish.** Each material is matte, satin or glossy (§3).
- **Edges by light.** An edge is a lit bevel and a soft shadow, never a drawn line.
- **Touched by hands.** Edges are worn where people grab, corners chipped where carts hit, the anvil bright only where it is struck.
- **Weight is visible.** You should be able to guess the weight of everything.
- **Magic breaks through from inside.** Crystal pushes the rock apart, runes glow in a deep cut, a core sits behind glass. It is never a sticker on top.
- **Wet, oily and polished are rare,** so they mean something: fresh quenching oil, the skin of a slime, the surface of a portal.

## 3. Materials

Colours: [Colour and Light §2](Colour_and_Light.md#2-craft-palette). Smoothness is the value in the URP Lit material.

| Material | Look | Smoothness | Prompt piece |
|---|---|---|---|
| Oak | Honey or grey, satin, a few long shallow grain grooves | 0.25–0.4 | `solid oak, satin, with a few long shallow grain grooves` |
| Stone | Blue-grey, matte, each block one even tone, lighter worn edges, a few cracks and chipped corners. Floor slabs are satin, so that they carry coloured light | 0.1–0.25; floor slabs up to 0.36 | `matte blue-grey stone, each block one even tone, with lighter worn edges and a few modelled cracks` |
| Iron | Blue-grey, dull satin, edges worn lighter, a few shallow hammer dents | 0.3–0.4 | `dark blue-grey forged iron, matte, with edges worn lighter and a few shallow hammer dents` |
| Steel | Struck faces and blades only: bright, glossy | 0.6–0.75 | `bright polished steel` |
| Brass and bronze | Brass only on what is precious or can be turned: glossy, one broad highlight. Bronze on capitals and rings: dark, dull, satin | Brass 0.6–0.75; bronze 0.35–0.45 | `glossy brass with one broad soft highlight; dark, dull bronze` |
| Leather and rope | Thick, satin, rounded edges, heavy stitching | 0.25–0.4 | `thick satin leather with rounded edges and heavy stitching, coarse rope` |
| Glass | Translucent, faintly lilac, in leaded panes, softly glowing where light passes | 0.85–0.95 | `translucent, faintly lilac glass in leaded panes, glowing softly` |
| Cloth | Felted wool: thick, matte, in a few broad soft folds. Linen canvas: heavy, rough, matte, in a coarse plain weave of thick uneven threads that stays visible, with a few large heavy folds | 0.05–0.2 | `thick matte felted wool in a few broad soft folds; heavy, rough, matte linen canvas in a coarse plain weave of thick, slightly uneven threads, with a few large heavy folds` |

Matte is below 0.25, satin 0.25 to 0.5, glossy 0.6 and above. The iron piece says matte because image models over-polish iron.

Only magic and the elements are saturated, always with emission, in the [element colours](Colour_and_Light.md#3-element-colours).

## 4. Space and Composition

The camera follows behind a small figure, so every place is a picture with a person in it.

- **Foreground, figure, spectacle, depth.** Frame with something dark and near, leave the middle open to play, set the spectacle behind it, let the distance dissolve.
- **Scale by comparison.** A doorway is one and a half players high, a hall five; a guardian's arena has no visible ceiling.
- **Size by small parts.** A big thing shows its size by small repeated parts (courses, panes), thin glowing lines and leading, a known small thing beside it and haze towards its far end.
- **Clutter in islands.** Dress corners and walls, keep floors and ways clear. A path is at least three players wide to the eye.
- **Every place can be drawn with five shapes.** If it can't, remove something.

## 5. Prompt Pieces

**`COMPOSITION`**

```text
Composed in layers: a dark, near foreground frame; an open middle ground with a small figure for scale; the one great shape of the place behind it; a distance that dissolves in haze.
```

Material pieces: the last column of §3. Name each material once, where the subject is described.

## 6. Open Questions

- The clean surfaces of §2 and the smoothness values of §3 are untested in Unity. Confirm them on the first rebuilt material, the workshop wall or the oak.
