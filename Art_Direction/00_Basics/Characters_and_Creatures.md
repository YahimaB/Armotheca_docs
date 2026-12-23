# Characters and Creatures

> Who designs anything alive in *Armotheca* follows this, so that artisans, helpers and creatures read as one cast.
> **Map:** [_Art_Map](../_Art_Map.md) · **Look and tiers:** [Style §2](Style.md#2-target-look) · **Player:** [Player](../01_Shared/Player.md) · **Mobs:** [_Mob_Roster](../../GDD/03_Entities/Mobs/_Mob_Roster.md)

## 1. Shared Rules

- Everything alive is **Hand tier**: the most stylised shapes of the game, in realistic materials (wool, leather, bark, ice, hide).
- **One clear idea** per creature, readable as a black shape at 8 m.
- **One strong colour** per figure on shared neutrals; a thin rim of light draws it off the background.
- **Eyes are lights.** Small, round and warm on friends; the realm's counter colour on creatures.
- **Slightly comic when calm, frightening when it winds up.** No spikes, skulls or gore.
- **Model must have:** every mob has clear wind-up parts (jaws, tails, claws) that can move on their own, so attack telegraphs read as body motion.

## 2. Families

| Family | Look | Proportions |
|---|---|---|
| **Artisans** | Sturdy, round-shouldered, hooded. The face is flat darkness with two warm eyes and a small smile. One accent colour each on shared grey and leather | About six heads tall with the hood; oversized hands and boots |
| **Imps** | Household spirits, not demons: pot-bellied, brick-red, short dark horns, ember eyes, always carrying too much | Small and round, much smaller than an artisan; height not set yet |
| **Creatures** | Grow out of their realm's material: a stalker is a bramble hedge with teeth, a slime is a drop of night sky | Round, simple bodies; one moving part that winds up before an attack |
| **Apex Guardians** | Landscape that stands up. At rest it can be mistaken for part of its arena; awake it fills the frame. Its catalyst glows inside its body and is the brightest thing in the realm | Ten times an artisan's height or more |

## 3. Prompt Pieces

**`ARTISAN`**: replace the coat colour per player (`cobalt-blue`, `forest-green`, `crimson`, `mustard-yellow`).

```text
A sturdy artisan with the proportions of a grown adult, about six heads tall, with long legs, in a pointed grey felted-wool hood with a short shoulder cape, a short <colour> linen work coat, a broad leather belt with hammer and tongs, grey trousers and heavy brown boots, with oversized bare hands of warm-toned skin. Inside the hood there is only flat darkness, two round, warm glowing eyes and a small friendly smile drawn as one soft curved line.
```

**`IMP`**

```text
A little brick-red imp, round as a pear with a big pot belly, a household spirit and not a demon, much smaller than the artisan, with short dark horns, small ears and two ember-glowing eyes, carrying more than it can hold.
```

**`CREATURE`**: the pattern of a `MOB_` piece in a realm's Mobs doc.

```text
A <creature>, built from one clear idea: <idea>. Its body is made of <the realm's material>, in round, simple shapes, with <counter colour> glowing eyes. It is a little comic and clearly dangerous.
```

**`GUARDIAN`**

```text
A colossal being of <the realm's material>, at least ten times as tall as the small figure before it, like a piece of the landscape that has stood up. Inside its body floats <its catalyst>, the brightest point of the picture, lighting it from inside.
```

## 4. Open Questions

- The height of imps is not set, and the size of guardians in §2 is a first target; lock both with the first concept of each.
