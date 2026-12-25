# Colour and Light

> Who colours, lights or adds glow to anything in *Armotheca* follows this, so that magic stays rare and every frame reads.
> **Map:** [_Art_Map](../_Art_Map.md) · **Look:** [Style](Style.md) · **Surfaces:** [Shapes and Materials](Shapes_and_Materials.md)

## 1. Colour Rule

**Muted world, saturated magic.** About 90% of a frame is calm colour, about 10% is glow.

- Contrast in this order: temperature (a warm and a cool side), then brightness (the place to go is brightest), then saturation (only on magic).
- Shadows are coloured, never black or grey: violet-blue in the workshop, the dark colour of the realm outside it.
- Pure white is only the core of a glow. Pure black is only the inside of a hood and the void.
- Brass means "use me": grips, valves, levers and locks carry it.

## 2. Craft Palette

| Material | Light side | Shadow side |
|---|---|---|
| Honey oak: benches, beams, crates | `#B98F5E` | `#5E4638` |
| Grey oak: floors, old planks | `#93857A` | `#473F45` |
| Dome glass, translucent and faintly lilac | `#C9B8E8` | `#5E5478` |
| Cool stone | `#8F97A6` | `#3E4254` |
| Blue iron | `#74829A` | `#2E3444` |
| Brass | `#CFA047` | `#6B4A24` |
| Leather and rope | `#8A5A3A` | `#3F2A26` |

## 3. Element Colours

One colour per element. Models and VFX use it for emission, UI for element icons and badges. Each element also has its own glow shape, so it reads without colour.

| Element | Core | Colour | Falloff | Shape of its glow |
|---|---|---|---|---|
| Physical | `#F2F5F8` | `#9AA7B4` neutral steel | `#4A5562` | A clean glint along an edge |
| Fire | `#FFE3A1` | `#FF6A2B` orange-red | `#8E1F12` | Licking, rising, broken by dark crust |
| Frost | `#F1FDFF` | `#4FD8F0` cyan | `#1C4F86` | Sharp facets, mist that sinks |
| Lightning | `#FFFDE0` | `#FFD83D` yellow | `#8A5A12` | Thin forks that jump and vanish |
| Arcane | `#FFE0FF` | `#C04DFF` purple-magenta | `#4A1A7A` | Swirls, orbiting motes, runes |
| Holy | `#FFFFFF` | `#FFE7A8` warm gold-white | `#B98A3C` | Soft rays, slow drifting dust |

## 4. Light

Light is physically based: soft shadows that darken where things touch, colour bounced from one surface onto the next, each material's own highlight, and haze that carries the light. A plain model in good light is finished; a rich model in flat light is not.

| Rule | In the workshop | In the realms |
|---|---|---|
| Key light | Warm gold from one side, through the hall's open sides | One coloured source that belongs to the place: lava, ice, a star, rot |
| Fill | Soft violet-blue, strong enough to see every tool | Weak: shadows may be deep, but paths stay readable |
| Accents | Many small pools: portals, forge, sigils, starlight through the dome | Few and far apart; each marks something worth walking to |
| Air | Glowing motes in the shafts of light | Fog, ash, snow or spores |

- Two colours of light per place, one warm and one cool. A third only for a story moment. The pair of each place is in its Scene doc ([_Art_Map › Places](../_Art_Map.md#places)).
- Rim light on everything that moves: players, creatures, carried items.
- Light leads: the next door, the exit and a rare vein are brighter than what surrounds them.
- Every light has a source one can point at.
- No place a player can stand falls to black.

## 5. Glow Budget

| Volume | Who uses it | What it does |
|---|---|---|
| **Silence** | Walls, furniture, common props | No emission. This is most of the world |
| **Whisper** | Runes at rest, raw ore, flasks, imps' eyes | A faint steady light that tints only its own surface |
| **Voice** | An open door, a working station, a Masterwork, a rune engine | Lights its surroundings and moves slowly |
| **Thunder** | A door being bought, a Flawless weapon, an Apex Guardian, the Great Crucible | Colours the whole room, throws moving shadows, sends particles through the air |

- At most one Thunder and three Voices in a frame. A new Thunder silences the old one.
- After a Thunder the room stays dimmer than before for a second or two.
- Quality climbs the volumes: Crude and Standard are silent, Masterwork whispers, Flawless speaks.

## 6. Prompt Pieces

**`LIGHT_WORKSHOP`**: what every picture inside the hall shares. The key light is written in each shot.

```text
Soft violet-blue fill, small pools of forge, candle and rune light, glowing motes in the shafts of light. Shadows are luminous violet-blue, never black.
```

**`LIGHT_REALM`**: the pattern of the `LIGHT_<ID>` piece in each place's Scene doc.

```text
One strong <main colour> light that comes from <source>, against a weak <counter colour> fill. Deep shadows in <dark colour of the realm>, never neutral black; the path stays readable. <Fog | ash | snow | spores> in the air carries the light.
```

**`GLOW_<ELEMENT>`**: one line per element, built from §3.

```text
Fire: orange-red glow with a pale yellow core, licking and rising, broken by dark crust.
Frost: cyan glow with a white core, sharp facets, mist that sinks.
Lightning: yellow glow, thin forks that jump and vanish.
Arcane: purple-magenta glow, slow swirls, orbiting motes, simple runes.
Holy: warm gold-white glow, soft rays, slow drifting dust.
Physical: no glow, only a clean steel glint along the edge.
```

## 7. Open Questions

- The workshop's warm gold key light comes "through the hall's open sides" (§4) from no named source, against "every light has a source". Name it.
- Does the light of the workshop change with its workshop tier, up to open starlight at the Astral Forge? §4 describes the first workshop tier.
