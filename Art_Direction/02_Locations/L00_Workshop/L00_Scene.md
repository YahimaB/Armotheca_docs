# The Workshop: Scene

> The look of the workshop, for whoever draws, builds or prompts it.
> **Place:** [L00_Workshop](../../../GDD/04_Locations/L00_Workshop/L00_Workshop.md) · **Building:** [L00_Architecture](L00_Architecture.md) · **Layout:** [L00_Plan](L00_Plan.md) · **Characters:** [L00_Characters](L00_Characters.md) · **Props:** [L00_Props](L00_Props.md) · **Look:** [Style](../../00_Basics/Style.md) · **Building a prompt:** [Prompting §3](../../00_Basics/Prompting.md#3-building-a-prompt)

## In Short

| | |
|---|---|
| **Feeling** | An ancient forge floating at the end of the universe, where magic is always at work: awe first, home second |
| **World colours** | Blue-grey stone, dark iron, bronze, lilac glass, oak |
| **Light** | Golden light from one side `#FFC98A` / violet shade `#6E6AA8`; the portals, the forge and the forge-heart are the brightest lights; orange only where something burns: the forge-heart, the forge, the lava behind one door |
| **Shadows and air** | Deep violet-blue shadows; glowing motes everywhere |
| **The one spectacle** | The Threshold of Portals: a wall of doors into other worlds |
| **Must be recognisable** | A giant anvil floating in the void; on it the six-sided hall under a glass dome on six ribs; the bench on a crystal window above the forge-heart; the wall of four rune doors; open sides; the broken horn with the ruined Crucible Hall; the round tower of void-room doors on the heel |

## Prompt Pieces

The building: [L00_Architecture](L00_Architecture.md). The light is [`LIGHT_WORKSHOP`](../../00_Basics/Colour_and_Light.md#6-prompt-pieces), plus:

**`LIGHT_L00`**

```text
Warm golden light falls in from the open side; the far side stays cool violet from the sigils, with pale starlight through the glass. The brightest lights are the hall's magic and its fires; orange comes only from fire and molten metal. Shadows are deep violet-blue, not black.
```

## Key Shots

Each shot is the subject of one picture. Replace every `<NAME>` with the piece of that name: [`ARTISAN`](../../00_Basics/Characters_and_Creatures.md#3-prompt-pieces) in the given coat colour, `L00_` pieces from [L00_Architecture](L00_Architecture.md), the others from [L00_Props](L00_Props.md) and [L00_Characters](L00_Characters.md).

**`SHOT_L00_01` The Workshop in the Void**: the whole workshop from outside, at the moment a Flawless weapon is made; the picture that explains the game. Reference image: the [blockout](L00_Workshop_Blockout.png), with this line before the prompt: `Turn this grey blockout into a finished picture. Keep its shapes, proportions and camera exactly; replace every grey surface with the materials described below.`

```text
<L00_ANVIL> Seen from the side, from a little above the level of the hall's floor, looking straight at the anvil's long side through a wide-angle lens, so that the anvil's whole outline shows against the stars: the horn points to the left, and the heel with the tower is on the right. The whole anvil fills most of the frame. No people. <L00_HORN> <L00_HALL_OUTSIDE> Near the front edge, in the middle, stands <MAILBOX_NEXUS>. <L00_ROOF_OUTSIDE> <L00_TOWER_OUTSIDE> <L00_FORGE_HEART> At this very moment the light bursts out of the dome's open top as a single brilliant beam of white-gold light shooting into space, lighting the dome from inside. The beam is the brightest light. The mood is awe and pride, with one wound: an ancient forge at the end of everything, whole except for its broken horn.
```

**`SHOT_L00_02` The Threshold of Portals**: the spectacle of the workshop; four doors, four worlds, in the straight north wall.

```text
A symmetrical, slightly low-angle view inside a vast six-sided stone hall, looking straight at one wall, eighteen metres long and nine high: <L00_WALL> Beyond the left pillar the hall is open to the stars; beyond the right pillar the next wall turns back towards us at the wide angle of a hexagon. <L00_DOME_INSIDE> In the middle of the wall stand <MAGIC_DOORS> Before the second arch stands <ARTISAN crimson>, seen from behind, one hand raised against the light. The arch is one and a half times the artisan's height; the wall towers far above. A wind from the doors pulls at the hood and coat. Beside each arch stands <PORTAL_BASKET>; one holds ore that still smokes. <L00_FLOOR> Glowing lines cut into the floor run from each arch towards the crystal window, each in the colour of its door. The arches are the light: lime, orange and violet spill across the glossy floor and draw a bright rim around the figure. The mood is a held breath before a journey; the air hums with power.
```

**`SHOT_L00_03` The Forge Corner at Work**: craft at close range; heat, weight, and magic forged into metal. The metal stations stand along the north-east wall, between the corner pillar beside the portals and the tower. The forge is the key light here: leave out the first clause of `LIGHT_WORKSHOP` and the first sentence of `LIGHT_L00`.

```text
A medium-wide shot from a slightly low camera of the metal stations along one wall of a vast six-sided stone hall, during work. <ARTISAN forest-green> Seen from the side, the artisan brings a hammer down on a glowing orange blade on <STATION_ANVIL>. Behind the anvil rises <STATION_FORGE>. On the left stands <STATION_QUENCHING_BASIN>. An oak rail with brass hooks holds tools only: tongs, hammers and rough, unfinished wooden hilts. The stations stand against <L00_WALL> The wall is nine metres high, five times the artisan's height: the forge with its hood reaches less than half-way up, and bare wall continues far above it before the roof begins. At the right end the wall runs straight into a round stone tower, open towards the hall in one wide arch almost as tall as the wall, with violet and cyan light deep inside. <L00_DOME_INSIDE> At the moment of the strike a line of violet sigils flares along the blade. Sparks leave it in one clear fan of gold, and a few turn violet and hang in the air as tiny sigils before they fade. The forge is the key light: strong orange from behind and to the left. The mood is concentrated, hot and charged, as if every strike seals something.
```

**`SHOT_L00_04` The Void Merchant's Stall**: the small shop that brings strange goods into the hall, at its open south-east side.

```text
A wide view from inside a vast six-sided stone hall, looking straight out through one of its open sides, where a travelling market stall stands as if it had grown there overnight. The camera is slightly low and far enough back that the stall fills only the lower half of the frame. At the left edge of the frame rises the curved wall of a round tower, at the right edge a massive Gothic corner pillar; both are ancient blue-grey stone, built of small weathered blocks at real size, each no bigger than a loaf of bread, and the pillar carries a glowing violet sigil panel and a faceted bronze capital. A carved stone beam runs from the tower to the pillar nine metres above the floor, five times the artisan's height; the stall's canopy reaches only a third of the way up to it. From the tower to the pillar and from the floor to that beam the hall is completely open: behind the stall, above its counter and between its posts we see only black space full of stars. The flagstones end at a flat strip of worn dark iron, level with the floor and three metres wide, and beyond its straight, polished edge golden dust drifts off into the void. The stall is <MERCHANT_CART> <ARTISAN mustard-yellow> The artisan leans over the counter, half turned away from us. Behind the counter waits <VOID_MERCHANT> <MERCHANT_GOODS> <L00_DOME_INSIDE> The mood is curious, secret and a little uncanny, but friendly.
```

**`SHOT_L00_05` The Tower of Void Rooms**: the inside of the tower; eight doors on every level, the rune lift as the only way up, and room to grow upwards.

```text
<L00_TOWER_INSIDE> Seen from the ground floor looking steeply up through a wide-angle lens; warm golden light spills in from the hall across the floor. About a third of the doors are in use: <VOID_DOOR_LIT> The other doors are dark stone slabs with a faint trace of sigils, waiting. The whole open middle is filled by <RUNE_LIFT>, hovering between the second and third levels. On it stands <ARTISAN mustard-yellow>, rising, small against the tower. The lit doors are the warm light, a ring of amber windows on every level; pale blue starlight falls from the open top in soft shafts. The mood is ambition and quiet wonder: many small factories at work, and room for many more.
```

## Selected

**06 The Forge Corner at Work** and **07 The Void Merchant's Stall** show the whole target look: a near-realistic hall behind Hand-tier props and characters. Their artisans are about five heads tall where six are asked; in 07 the stall stands beside the opening, not in it. The other three were made as photoreal matte paintings, before the stylised-realism target: valid for World tier (stone, iron, glass, the void, scale) and for what stands where; their props and artisans are not Hand tier ([References §1](../../00_Basics/References/References.md#1-roles)). 03 was replaced by 06, 04 by 07. Prompts and AI model: [Art/prompts.json](Art/prompts.json).

| 01 The Workshop in the Void | 02 The Threshold of Portals | 06 The Forge Corner at Work |
| --- | --- | --- |
| <img src="Art/L00_Workshop_Art_01_Workshop_in_the_Void.jpg" alt="01 The Workshop in the Void" style="max-width:400px; max-height:400px;"> | <img src="Art/L00_Workshop_Art_02_Threshold_of_Portals.webp" alt="02 The Threshold of Portals" style="max-width:400px; max-height:400px;"> | <img src="Art/L00_Workshop_Art_06_Forge_Corner_at_Work.webp" alt="06 The Forge Corner at Work" style="max-width:400px; max-height:400px;"> |

| 07 The Void Merchant's Stall | 05 The Tower of Void Rooms |
| --- | --- |
| <img src="Art/L00_Workshop_Art_07_Void_Merchants_Stall.webp" alt="07 The Void Merchant's Stall" style="max-width:400px; max-height:400px;"> | <img src="Art/L00_Workshop_Art_05_Tower_of_Void_Rooms.webp" alt="05 The Tower of Void Rooms" style="max-width:400px; max-height:400px;"> |
