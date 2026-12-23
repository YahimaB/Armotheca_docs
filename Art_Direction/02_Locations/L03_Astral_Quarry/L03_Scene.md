# Astral Quarry: Scene

> The look of the realm between the stars, for whoever draws, builds or prompts it.
> **Place:** [L03_Astral_Quarry](../../../GDD/04_Locations/L03_Astral_Quarry/L03_Astral_Quarry.md) · **Mobs:** [L03_Mobs](L03_Mobs.md) · **Props:** [L03_Props](L03_Props.md) · **Look:** [Style](../../00_Basics/Style.md) · **Building a prompt:** [Prompting §3](../../00_Basics/Prompting.md#3-building-a-prompt)

## In Short

| | |
|---|---|
| **Feeling** | Silence between the stars: somebody mined the sky here and then left |
| **World colours** | Indigo rock, pale dust, old gold |
| **Light** | Soft star violet `#9A6BFF` from everywhere / short, hard lightning yellow `#FFD83D` |
| **Shadows and air** | Deep indigo shadows; pale dust that drifts off the edges, and upwards |
| **The one spectacle** | A broken moon held together by golden rings |
| **Must be recognisable** | Floating indigo rock, quartz like frozen light, old golden rings, a broken moon |

## Prompt Pieces

**`PLACE_L03`**

```text
A quarry that floats in open space: dozens of indigo rock islands hang at different heights, cut in clean giant steps. Pale dust lies on them and drifts off their edges in thin veils. Wooden gangways with iron chains and old cranes of oak and brass connect the nearest islands. Above it all hangs an enormous pale moon that has broken into five pieces; three huge rings of old gold, engraved with runes, turn slowly around it and hold it together. Everything is very still.
```

**`LIGHT_L03`**

```text
A gentle star violet without a visible direction, with the moon as the brightest place; the rings throw thin golden reflections over the dust. Shadows are deep indigo, never neutral black. The sky is deep indigo with two layers of stars and a faint band of nebula. Dust floats in the air.
```

## Key Shots

Each shot is the subject of one picture. Replace every `<NAME>` with the piece of that name: [`ARTISAN`](../../00_Basics/Characters_and_Creatures.md#3-prompt-pieces) in the given coat colour, [`EXIT_PORTAL` and `AETHER_CHUTE`](../../01_Shared/Realm_Props.md), `MOB_` pieces from [L03_Mobs](L03_Mobs.md), `NODE_` pieces from [L03_Props](L03_Props.md).

**`SHOT_L03_01` Under the Broken Moon**: the arrival and the spectacle of the realm.

```text
A breathtaking wide view over the quarry, seen from behind <ARTISAN cobalt-blue>, who stands small at the edge of a round stone platform in the lower third, beside <EXIT_PORTAL> <AETHER_CHUTE> Between the pieces of the moon shines a soft white-violet light. The mood is silent, solemn and infinitely wide.
```

**`SHOT_L03_02` The Quartz Terrace**: gathering; light that has become stone.

```text
A medium-wide shot of a mined terrace on a floating rock. <ARTISAN forest-green> kneels before <NODE_QUARTZ_CLUSTER>, one hand on the crystal, a pickaxe on the ground. A wooden cart with iron wheels stands on short rails that end in empty space. In the dust old footprints lead to the edge and do not come back. The crystals are the key light: violet from below on the hood, the hands and the cart; a small amber lantern on the cart is the only warm point. Dust floats upwards as if it had forgotten how to fall. The mood is tender, mystic and a little lonely.
```

**`SHOT_L03_03` Star Metal and Slimes**: the deep grounds; lightning, swarm and movement.

```text
A dynamic wide shot on a narrow floating ridge during a storm without clouds. <ARTISAN crimson> swings a glowing sword in a broad arc; <ARTISAN mustard-yellow> hammers behind at <NODE_STAR_METAL_VEIN>. Around them hop a dozen of these: <MOB_VOID_SLIME> Two have just been hit and have burst into slow violet drops. Short hard flashes of yellow light cut the soft violet and throw sharp shadows across the ridge. In the distance the broken moon glows through haze. The mood is electric, quick and strange.
```

**`SHOT_L03_04` The Arena of the Astral Sovereign**: the spectacle; a king made of sky.

```text
An epic, symmetrical low-angle view over a perfectly round plate of polished dark stone that floats in space. <ARTISAN cobalt-blue> stands tiny at its near edge, seen from behind. Golden lines of an old star map are inlaid in the stone and glow where the figure has stepped. Above the middle of the plate hovers <MOB_ASTRAL_SOVEREIGN> Behind it, small stars begin to fall in a wide circle, each with a thin yellow trail. Everything else is deep violet and indigo with golden edges. The mood is royal, cold, silent and immense.
```
