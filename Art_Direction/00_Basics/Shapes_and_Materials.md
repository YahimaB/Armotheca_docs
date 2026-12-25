# Shapes and Materials

> Who shapes, textures or composes anything in *Armotheca* follows this, so that every asset has the right weight, surface and place in the frame.
> **Map:** [_Art_Map](../_Art_Map.md) · **Look and tiers:** [Style §2](Style.md#2-target-look) · **Colours:** [Colour and Light](Colour_and_Light.md) · **Budgets and export:** [3D Modeling Guidelines](../../Guidelines/Modeling_Guidelines.md)

## 1. Shape

1. **Silhouette first.** Every asset is recognisable as a flat black shape from the gameplay camera, third person at 4–8 m.
2. **Thickness and bevel by tier** ([Style §2](Style.md#2-target-look)). Thin parts of Hand-tier assets disappear at gameplay distance, so they get the most extra thickness.
3. **No razor edges.** Every hard edge has a visible bevel or wear, as wide as its tier asks.
4. **Hand-made imperfection.** Uneven plank lengths, stones that are not perfect boxes, craft that leans a few degrees. Weapons and stations may be more regular.
5. **Oversized key details, Hand tier only.** Rivets, bolts, hinges and knots are larger and fewer than in reality. World and Set tiers keep them at near-real size.
6. **Two families of shape.** Posts, planks and wedges are craft. Arches, rings and spirals are magic, and magic is perfectly round. Where they meet is a hero object: a brass ring in an oak frame.

## 2. Surface

- **Real material, simplified.** Grain, pores, weave and roughness are those of the real material, with fewer and larger features. No scanned photo noise, no flat painted fills.
- **Touched by hands.** Edges are worn where people grab, corners chipped where carts hit, the anvil bright only where it is struck.
- **Weight is visible.** You should be able to guess the weight of everything.
- **Magic breaks through from inside.** Crystal pushes the rock apart, runes glow in a deep cut, a core sits behind glass. It is never a sticker on top.
- **Wet, oily and polished are rare,** so they mean something: fresh quenching oil, the skin of a slime, the surface of a portal.

## 3. Materials

Colours: [Colour and Light §2](Colour_and_Light.md#2-craft-palette). Smoothness is the value in the URP Lit material.

| Material | Look | Smoothness | Prompt piece |
|---|---|---|---|
| Oak | Honey or grey, straight simplified grain, worn smooth where gripped | 0.2–0.35 | `solid oak with clear, simplified grain, worn smooth at the grips` |
| Stone | Blue-grey blocks, real pores and weathering, chipped corners; worn floors carry a soft sheen | 0.1–0.3, floors up to 0.5 | `ancient blue-grey stone blocks with real pores, weathering and chipped corners` |
| Iron | Blue-grey, forged, soot in the recesses, bright only where struck | 0.4–0.6 | `dark blue-grey forged iron, sooty in the recesses, bright where it is struck` |
| Brass | Only on what is precious or can be turned; polished by touch | 0.6–0.75 | `brass, polished by hands on grips, valves and levers` |
| Leather and rope | Thick, creased, stitched with heavy thread | 0.25–0.4 | `thick creased leather with heavy stitching, coarse rope` |
| Glass | Translucent, faintly lilac, in leaded panes | 0.85–0.95 | `translucent, faintly lilac glass in leaded panes, with true reflections` |
| Cloth | Felted wool and linen canvas with a visible weave | 0.05–0.2 | `felted wool and linen canvas with a visible weave` |

Only magic and the elements are saturated, always with emission, in the [element colours](Colour_and_Light.md#3-element-colours).

## 4. Space and Composition

The camera follows behind a small figure, so every place is a picture with a person in it.

- **Foreground, figure, spectacle, depth.** Frame with something dark and near, leave the middle open to play, set the spectacle behind it, let the distance dissolve.
- **Scale by comparison.** A doorway is one and a half players high, a hall five; a guardian's arena has no visible ceiling.
- **Clutter in islands.** Dress corners and walls, keep floors and ways clear. A path is at least three players wide to the eye.
- **Every place can be drawn with five shapes.** If it can't, remove something.

## 5. Prompt Pieces

**`COMPOSITION`**

```text
Composed in layers: a dark, near foreground frame; an open middle ground with a small figure for scale; the one great shape of the place behind it; a distance that dissolves in haze.
```

Material pieces: the last column of §3. Name each material once, where the subject is described.

## 6. Open Questions

- The thickness and bevel values of the tiers and the smoothness ranges of §3 held on the workshop's models (Hand: forge, anvil, tools; Set: cart, doors, furniture; World: pillar, beam, arches). Plain iron reads best at smoothness 0.3 to 0.4, below the 0.4 to 0.6 of §3: lower the range, or keep it for worn faces only?
- First World-tier surfaces, the workshop wall and floor: the smoothness ranges hold (wall 0.1–0.3, floor up to 0.5). The most worn wall blocks are rounder than the 1–3% bevel of [Style §2](Style.md#2-target-look), to match picture 07. Widen the tier's value, or keep it and treat old masonry as the exception?
