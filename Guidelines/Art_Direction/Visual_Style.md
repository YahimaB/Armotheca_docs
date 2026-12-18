# Visual Style

> Who designs, colours, lights or animates anything in *Armotheca* follows this, so that every place and every object belongs to the same world.
> **Modeling:** [3D Modeling Guidelines](../Modeling_Guidelines.md) · **UI structure:** [UI Composition](../UI_Composition.md) · **Concepts:** [Concept Art Workflow](Concept_Art_Workflow.md) · **Location prompts:** [04_Locations](04_Locations) · **Game context:** [Vision](../../GDD/00_Overview/Vision.md)

**Contents:** [1. Element Colours](#1-element-colours) · [2. The Idea](#2-the-idea) · [3. Three Words](#3-three-words) · [4. What the References Teach](#4-what-the-references-teach) · [5. Colour](#5-colour) · [6. Light](#6-light) · [7. Glow Budget](#7-glow-budget) · [8. Materials and Surface](#8-materials-and-surface) · [9. Space and Composition](#9-space-and-composition) · [10. Locations](#10-locations) · [11. Characters and Creatures](#11-characters-and-creatures) · [12. Magic in Motion](#12-magic-in-motion) · [13. Interface](#13-interface) · [14. Do and Don't](#14-do-and-dont) · [15. Review Checklist](#15-review-checklist) · [16. Open Questions](#16-open-questions)

---

## 1. Element Colours

Each element has one colour. Models and VFX use it for emission; UI uses it for element icons and badges. The core is the brightest point of a glow, the colour is what the eye remembers, the falloff tints what lies around it.

| Element | Colour | Core | Colour value | Falloff | Shape of its glow |
|---|---|---|---|---|---|
| Physical | Neutral steel | `#F2F5F8` | `#9AA7B4` | `#4A5562` | A clean glint along an edge |
| Fire | Orange-red | `#FFE3A1` | `#FF6A2B` | `#8E1F12` | Licking, rising, broken by dark crust |
| Frost | Cyan | `#F1FDFF` | `#4FD8F0` | `#1C4F86` | Sharp facets, mist that sinks |
| Lightning | Yellow | `#FFFDE0` | `#FFD83D` | `#8A5A12` | Thin forks that jump and vanish |
| Arcane | Purple-magenta | `#FFE0FF` | `#C04DFF` | `#4A1A7A` | Swirls, orbiting motes, runes |
| Holy | Warm gold-white | `#FFFFFF` | `#FFE7A8` | `#B98A3C` | Soft rays, slow drifting dust |

Colour never carries a meaning alone. Every element also has its own glow shape, so it reads for colour-blind players and at a distance.

---

## 2. The Idea

**An ancient workshop at the edge of an impossible night.**

*Armotheca* is about craftspeople with oversized tools, living in a place that should not exist. Everything people made is honest: stone, oak, iron, rope. Everything they did not make is wonder: light without a lamp, doors without a room behind them, ore that remembers the sky.

The style lives from this contrast. The more ordinary the bench looks, the stranger the thing glowing on it. We never decorate the ordinary to make it magical; we put magic beside it and let the light do the talking.

In one sentence: **hand-carved, believable craft, lit by something you can't explain.**

---

## 3. Three Words

Every image of the game answers to three words. A picture that misses one of them is not finished.

### Magical: magic is a light source

- Magic is never a pattern painted on a surface. It **emits**, and the world around it answers: a rune tints the stone it is cut into, a core colours the hands that carry it.
- It belongs to a thing. Glow has an origin you can point at: a rune, a core, a seam, a flask, a portal.
- It is friendly in the workshop and wild in the realms. The same purple is a lamp at home and a warning outside.

### Mystic: something is always withheld

- Show three quarters and hide one. Doors stand ajar, fog swallows the far wall, the void behind a window has no horizon.
- Old signs, no explanations. Runes, rings and reliefs look like a language nobody in the room can read.
- Faces stay secret. The artisans are two eyes and a small smile in the dark of a hood.
- Quiet comes first. Most of a scene is calm and dim, so the mystery has somewhere to live.

### Spectacular: one great thing per place

- Every room and every band of a realm has **one** spectacle: a giant ring, a bleeding tree, a river of fire, a broken moon. Everything else serves it.
- Spectacle comes from **scale and contrast**, not from the number of effects: a small figure before a huge shape, one saturated light in a muted room.
- It is earned. Corridors are narrow and dark so that halls can open; hits are short so that finishers can be long.

---

## 4. What the References Teach

What each image is for when modelling: [3D Modeling Guidelines §2](../Modeling_Guidelines.md#2-reference-breakdown). This is what they teach about picture, colour and light. We learn from them; we don't copy their designs.

| Reference | What we take | What we change |
|---|---|---|
| [AF_1](References/Alchemy_Factory/AF_1.jpg), [AF_5](References/Alchemy_Factory/AF_5.jpg) | Warm wood against cool, slightly violet shadow. Painted surfaces that stay calm. Two candles are enough to make a hall feel lived in | Our hall is stone and glass, not timber and plaster: an ancient six-sided hall under a glass dome, with stronger pools of light |
| [AF_2](References/Alchemy_Factory/AF_2.jpg), [AF_3](References/Alchemy_Factory/AF_3.jpg) | Simple leaves in two or three clear greens. Glowing flasks as the only bright spots in a row of machines | Our plants outside the workshop are never healthy: something glows inside them |
| [AF_4](References/Alchemy_Factory/AF_4.jpg) | A saturated portal in a pale, muted world: the eye goes there at once. Runes as a frame of small lights | Our portals show a place, not only a swirl, and stand in the half-dark |
| [GC_1](References/Goblin_Cleanup/GC_1.jpg), [GC_2](References/Goblin_Cleanup/GC_2.jpg) | One great device of gold rings and blue light that gives a whole room its centre. Clutter that tells who works here | No modern objects. Our clutter is tools, letters, ingots and tea |
| [GC_3](References/Goblin_Cleanup/GC_3.png) | Deep darkness cut by two colours of light, teal against orange. Rims of light that draw a silhouette out of the black | Each of our realms has its own pair of colours. No blood |
| [GC_4](References/Goblin_Cleanup/GC_4.png) | Creatures that are funny and dangerous at once. Arch behind arch, each darker than the last | Our creatures grow out of their realm's material |

**The formula:** the craft of the first, the light of the second, and a sky of our own.

---

## 5. Colour

### The rule

**Muted world, saturated magic.** About 90% of a frame is calm colour, about 10% is glow. If everything shines, nothing is magic.

### The craft palette

| Material | Light side | Shadow side |
|---|---|---|
| Honey oak: benches, beams, crates | `#B98F5E` | `#5E4638` |
| Grey oak: floors, old planks | `#93857A` | `#473F45` |
| Dome glass, translucent and faintly lilac | `#C9B8E8` | `#5E5478` |
| Cool stone | `#8F97A6` | `#3E4254` |
| Blue iron | `#74829A` | `#2E3444` |
| Brass, for what is precious or can be turned | `#CFA047` | `#6B4A24` |
| Leather and rope | `#8A5A3A` | `#3F2A26` |

- **Shadows are coloured, never black or grey:** violet-blue in the workshop, the dark colour of the realm outside it.
- **Pure white and pure black are reserved:** white for the core of a glow, black for the inside of a hood and for the void.
- **Brass means "use me".** Grips, valves, levers and locks carry it, so hands find them without a marker.

### Contrast of a frame

1. Temperature first: a warm side and a cool side in every picture.
2. Then brightness: the place to go is the brightest.
3. Saturation last, and only on magic.

---

## 6. Light

Light is our main tool. A plain model in good light is finished; a rich model in flat light is not.

| Rule | In the workshop | In the realms |
|---|---|---|
| Key light | Warm golden light from one side, falling in through the hall's open sides | One coloured source that belongs to the place: lava, ice, a star, rot |
| Fill | Soft violet-blue, strong enough to see every tool | Weak: shadows may be deep, but paths stay readable |
| Accents | Portals, forge, sigils, the column of starlight through the dome's opening: many small pools | Few and far apart; each marks something worth walking to |
| Air | Glowing motes in the shafts of light | Fog, ash, snow or spores that carry the light |

- **Two colours of light per place,** one warm and one cool. A third only for a story moment.
- **Rim light on everything that moves.** Players, creatures and carried items are always drawn off the background by a thin edge of light.
- **Light leads.** The next door, the exit and a rare vein are always brighter than what surrounds them.
- **Never flat.** If a screenshot still works in full brightness without shadows, it has no mood yet.

---

## 7. Glow Budget

Glow is the loudest thing we have, so it comes in four volumes. An object uses the volume of its importance, not of its artist's enthusiasm.

| Volume | Who uses it | What it does |
|---|---|---|
| **Silence** | Walls, furniture, common props | No emission at all. This is most of the world |
| **Whisper** | Runes at rest, raw ore, flasks, imps' eyes | A faint steady light that tints only its own surface |
| **Voice** | An open door, a working station, a Masterwork, a rune engine | Lights its surroundings and moves slowly |
| **Thunder** | A purchase of a door, a Flawless weapon, an Apex Guardian, the Great Crucible | Colours the whole room, throws moving shadows, sends particles through the air |

- At most **one Thunder** and **three Voices** in a frame. A new Thunder silences the old one.
- After a Thunder the room stays dimmer than before for a second or two. The pause is part of the effect.
- Quality is a climb through the volumes: Crude and Standard are silent, Masterwork whispers, Flawless speaks.

---

## 8. Materials and Surface

How surfaces are built is in the [3D Modeling Guidelines §3 and §6](../Modeling_Guidelines.md#3-shape-language). How they should feel:

- **Touched by hands.** Edges are worn where people grab, corners are chipped where carts hit, the anvil is bright only where it is struck.
- **Painted, not photographed.** Broad soft strokes, two or three tones per surface, grain only where it helps the shape. No photo textures, no noise for its own sake.
- **Thick and honest.** You should be able to guess the weight of everything.
- **Magic breaks through from inside.** Crystal pushes the rock apart, runes glow in a deep cut, a core sits behind glass. It is never a sticker on top.
- **Wet, oily and polished are rare,** so they mean something: fresh quenching oil, the skin of a slime, the surface of a portal.

---

## 9. Space and Composition

The camera follows behind a small figure, so every place is designed as a picture with a person in it.

- **Foreground, figure, spectacle, depth.** Frame with something dark and near, leave the middle open to play, set the spectacle behind it, let the distance dissolve.
- **Scale by comparison.** A doorway is one and a half players high, a hall five, a guardian's arena has no visible ceiling.
- **Arches, rings and spirals** are our shapes for magic; **posts, planks and wedges** are our shapes for craft. Where they meet is a hero object: a brass ring in an oak frame.
- **Crooked on purpose.** Craft leans a few degrees. Magic is perfectly round.
- **Clutter in islands.** Dress corners and walls, keep floors and ways clear. A path is at least three players wide to the eye.
- **Every place can be drawn with five shapes.** If it can't, remove something.

---

## 10. Locations

Each place has two light colours, one spectacle and one feeling. Full prompts to draw them are in [04_Locations](04_Locations).

| Place | Feeling | World colours | Light: main / counter | The one spectacle |
|---|---|---|---|---|
| [L00 Workshop](04_Locations/L00_Workshop/L00_Workshop_Prompts.md) | An ancient sanctum at the end of the universe | Blue-grey stone, bronze, lilac glass, oak | Golden light from one side `#FFC98A` / violet shade `#6E6AA8` | The Threshold of Portals: a wall of doors into other worlds |
| [L01 Verdant Corruption](04_Locations/L01_Verdant_Corruption/L01_Verdant_Corruption_Prompts.md) | Beauty that is sick | Black-green bark, moss, wet earth | Sickly lime `#A8E04A` / magenta rot `#B23A8E` | The heart tree, open like a wound and glowing inside |
| [L02 Pyroclastic Trench](04_Locations/L02_Pyroclastic_Trench/L02_Pyroclastic_Trench_Prompts.md) | Walking on something that sleeps | Basalt, obsidian, ash | Lava orange `#FF6A2B` / smoke blue `#4C5A78` | Falls of lava from a torn sky into the trench |
| [L03 Astral Quarry](04_Locations/L03_Astral_Quarry/L03_Astral_Quarry_Prompts.md) | Silence between the stars | Indigo rock, pale dust, old gold | Star violet `#9A6BFF` / lightning yellow `#FFD83D` | A broken moon held together by golden rings |
| [L04 Frostbite Cavern](04_Locations/L04_Frostbite_Cavern/L04_Frostbite_Cavern_Prompts.md) | Holding your breath | Deep blue ice, snow, black rock | Glacier cyan `#4FD8F0` / ember `#FFB066` from what people left | A cathedral of ice with something huge frozen in its wall |
| [Void Room](04_Locations/Void_Room/Void_Room_Prompts.md) | A toy factory in the night | Slate floor, brass, violet rims | Void violet `#7A5CFF` / lantern amber `#FFB45E` | The room itself: a lit platform hanging in nothing |

**The same craft goes everywhere.** The Exit Portal, the Aether Chute and the marks of earlier smiths are oak, iron and brass in every realm. Players always recognise the way home.

---

## 11. Characters and Creatures

**Artisans.** Sturdy, round-shouldered, big hands and boots. One strong colour each on shared grey and leather, readable at 8 m. Their eyes are the smallest and most important light of the game: warm, round, alive. Their look: [E_Player_Art](../../GDD/03_Entities/Player/E_Player/E_Player_Art.md).

**Helpers.** Imps are household spirits, not demons: pot-bellied, short horns, ember eyes, always carrying too much.

**Creatures** grow out of their realm: a stalker is a bramble hedge with teeth, a slime is a drop of night sky. They are built from one clear idea, slightly comic when calm and frightening when they wind up.

**Apex Guardians** are landscape that stands up. At rest one can be mistaken for a part of its arena; awake it fills the frame. Its catalyst glows inside its body and is the brightest thing in the realm.

---

## 12. Magic in Motion

- **Gather, release, linger.** Every effect draws inward first, happens fast, and leaves something behind: an ember, a ring on the floor, dust in the light.
- **Slow at rest, sudden in use.** Idle magic breathes at about one cycle in four seconds. Used magic is over in less than half a second.
- **Big shapes, few particles.** One clear ring says more than a hundred sparks. Sparks are the last 10%.
- **Danger has its own language.** Ground warnings are flat, hard-edged and red-orange in every realm, and no friendly effect ever looks like that.
- **Reward goes up, danger comes down or across.** Gold, levels and finished weapons rise; attacks fall or sweep.

---

## 13. Interface

The interface belongs to the same workshop: ink on warm parchment, dark iron frames, brass for what can be pressed. It stays quieter than the world behind it.

- Element colours only for elements. Brass for actions, parchment for text, red only for loss and danger.
- Signs in the world are short: a name, and one line below it.
- In the white-block build, panels are dark slate with warm text and amber accents. These values stay until the final look is designed.

---

## 14. Do and Don't

| Do | Don't |
|---|---|
| One glowing core on a plain oak bench | Glowing trims on every edge |
| Violet-blue shadows | Black or grey shadows |
| A single huge ring behind a small figure | Ten medium effects at once |
| Fog that hides the end of a hall | A hall that shows everything at the door |
| Runes cut deep, lit from inside | Runes as flat decals |
| Thick planks with three painted tones | Photo wood with fine grain |
| Creatures with one clear idea | Spikes, skulls and gore |
| Old, hand-made devices | Screens, cables, neon signs, plastic |

---

## 15. Review Checklist

- [ ] I can say in five words what this place or object is
- [ ] It is magical, mystic and spectacular: each word has something in the picture that earns it
- [ ] In black and white it still reads, and the eye goes where it should
- [ ] A warm and a cool side; shadows have a colour
- [ ] Glow covers about a tenth of the frame, with one Thunder at most
- [ ] Every light has a source one can point at
- [ ] Something is hidden
- [ ] It stands next to [AF_5](References/Alchemy_Factory/AF_5.jpg) (craft) and [GC_3](References/Goblin_Cleanup/GC_3.png) (mood) without looking foreign

---

## 16. Open Questions

- UI visual style in detail: fonts, frames and icon style are not designed yet; they go in §13.
- Does the light of the workshop change with its tier, up to open starlight at the Astral Forge? §10 describes the first tier.
- Concept art of the workshop now uses a photorealistic matte-painting style ([L00 prompts](04_Locations/L00_Workshop/L00_Workshop_Prompts.md)), while §8 asks for painted, not photographed surfaces. Is that only for concept art, or does the in-game look move towards stylized realism too?
