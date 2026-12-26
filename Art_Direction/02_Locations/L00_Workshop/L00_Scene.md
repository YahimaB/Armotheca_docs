# The Workshop: Scene

> The look of the workshop, for whoever draws, builds or prompts it.
> **Place:** [L00_Workshop](../../../GDD/04_Locations/L00_Workshop/L00_Workshop.md) · **Building:** [L00_Architecture](L00_Architecture.md) · **Layout:** [L00_Plan](L00_Plan.md) · **Characters:** [L00_Characters](L00_Characters.md) · **Props:** [L00_Props](L00_Props.md) · **Look:** [Style](../../00_Basics/Style.md) · **Building a prompt:** [Prompting §3](../../00_Basics/Prompting.md#3-building-a-prompt)

## In Short

| | |
|---|---|
| **Feeling** | An ancient forge floating at the end of the universe, where magic is always at work: awe first, home second |
| **World colours** | Blue-grey stone, dark iron, bronze, lilac glass, oak |
| **Light** | Golden light from one side `#FFC98A` / violet shade `#6E6AA8`; the portals, the forge and the forge-heart are the brightest lights; orange only where something burns: the forge-heart, the forge, the lava behind one door |
| **Shadows and air** | Luminous violet-blue shadows; glowing motes everywhere |
| **The one spectacle** | The Threshold of Portals: a wall of doors into other worlds |
| **Must be recognisable** | A giant anvil floating in the void; on it the six-sided hall under a glass dome on six ribs; the bench on a crystal window above the forge-heart; the wall of four rune doors; open sides; the broken horn with the ruined Crucible Hall; the round tower of void-room doors on the heel |

## Prompt Pieces

The building: [L00_Architecture](L00_Architecture.md). The light is [`LIGHT_WORKSHOP`](../../00_Basics/Colour_and_Light.md#6-prompt-pieces), followed by:

**`LIGHT_L00`**

```text
The far side stays cool violet from the sigils, with pale starlight through the glass. The brightest lights are the hall's magic and its fires; orange comes only from fire and molten metal.
```

## Key Shots

Each shot is the subject of one picture, in the sections of [Prompting §3](../../00_Basics/Prompting.md#3-building-a-prompt). Its `LIGHT.` section names the key light by hand: warm gold through the open sides, unless the shot has another. Replace every `<NAME>` with the piece of that name: [`ARTISAN` and `ARTISAN_FAR`](../../00_Basics/Characters_and_Creatures.md#3-prompt-pieces) in the given coat colour, [`LIGHT_WORKSHOP`](../../00_Basics/Colour_and_Light.md#6-prompt-pieces), `L00_` pieces from [L00_Architecture](L00_Architecture.md), the others from [L00_Props](L00_Props.md) and [L00_Characters](L00_Characters.md).

**`SHOT_L00_01` The Workshop in the Void**: the whole workshop from outside, at the moment a Flawless weapon is made; the picture that explains the game. Reference image: the [blockout](L00_Workshop_Blockout.png), with this line before the prompt: `Turn this grey blockout into a finished 3D game render. Keep its shapes, proportions and camera exactly; replace every grey surface with the materials described below.`

```text
FRAME. Seen from far away through a long lens, in deep focus, sharp from front to back: a straight side view from a little above the hall's floor, the horn pointing left, the heel with the tower on the right. The anvil with its broken horn spans four fifths of the frame's width, against a dense field of small stars and a faint violet nebula. The hall stands empty of people.

ANVIL. <L00_ANVIL> <L00_HORN> <L00_FORGE_HEART>

HALL. <L00_HALL_OUTSIDE> Near the front edge, in the middle, one quarter of a pillar's height, stands <MAILBOX_NEXUS>. <L00_ROOF_OUTSIDE> <L00_TOWER_OUTSIDE>

LIGHT. At this very moment the light of the forge-heart bursts out of the roof's open top ring as one single brilliant beam of white-gold light shooting straight up into space, lighting the glass from inside. The beam is the brightest light; orange comes only from the forge-heart and the lava doorway. Warm golden light from the left, from a source far out of frame, lies on the horn and the left pillars; the right side and the tower stay in cool violet light. Shadows are luminous violet-blue. The mood is awe and pride, with one wound: an ancient forge at the end of everything, whole except for its broken horn.
```

**`SHOT_L00_02` The Threshold of Portals**: the spectacle of the workshop; four doors, four worlds, in the straight north wall.

```text
FRAME. A symmetrical, low-angle wide shot inside a vast six-sided stone hall, looking straight at one wall, eighteen metres long. The wall fills the frame from side to side, and the dome shows above it.

HALL. <L00_WALL> At each end stands <L00_PILLAR>. <L00_BEAM> Beyond the left pillar the hall is open to the stars; beyond the right pillar the next wall turns back towards us at the wide angle of a hexagon. <L00_DOME_INSIDE> <L00_FLOOR> Glowing lines cut into the floor run from each arch towards the crystal window, each in the colour of its door.

DOORS. In the middle of the wall stand <MAGIC_DOORS> Beside each arch stands <PORTAL_BASKET>; one holds ore that still smokes.

FIGURE. Exactly one. <ARTISAN crimson> The artisan stands before the second arch, seen from behind, one hand raised against the light. A wind from the doors pulls at the hood and coat.

LIGHT. The arches are the key light: lime, orange and violet spill across the floor and draw a bright rim around the figure. Warm golden light falls in from the open side on the left. <LIGHT_WORKSHOP> <LIGHT_L00> The mood is a held breath before a journey; the air hums with power.
```

**`SHOT_L00_03` The Forge Corner at Work**: craft at close range; heat, weight, and magic forged into metal. The metal stations stand along the north-east wall, between the corner pillar beside the portals and the tower.

```text
FRAME. A medium-wide shot from a low camera of the metal stations along one wall of a vast six-sided stone hall, during work. The artisan at the anvil is in the middle of the frame, seen from the side; the wall rises out of the top of the frame.

HALL. <L00_WALL> The stations stand against it: the forge with its hood reaches less than half-way up, and bare wall continues far above it. At its left end stands <L00_PILLAR>. At the right end the wall runs straight into a round stone tower, open towards the hall in one wide arch almost as tall as the wall, with violet and cyan light deep inside.

STATIONS. Exactly three. On the left stands <STATION_QUENCHING_BASIN>. In the middle stands <STATION_ANVIL>. Behind the anvil rises <STATION_FORGE>. An oak rail with brass hooks on the wall holds tools only: tongs, hammers and rough, unfinished wooden hilts.

FIGURE. Exactly one. <ARTISAN forest-green> The artisan brings a hammer down on a glowing orange blade on the anvil. At the moment of the strike a line of violet sigils flares along the blade. Sparks leave it in one clear fan of gold, and a few turn violet and hang in the air as tiny sigils before they fade.

LIGHT. The forge is the key light: strong orange from behind and to the left, on the artisan, the anvil and the wall beside it. <LIGHT_WORKSHOP> <LIGHT_L00> The mood is concentrated, hot and charged, as if every strike seals something.
```

**`SHOT_L00_04` The Void Merchant's Stall**: the small shop that brings strange goods into the hall, at its open south-east side.

```text
FRAME. A low-angle wide shot with a 20mm wide-angle lens: the camera is at knee height, a few steps behind the artisan, tilted upwards, inside a vast six-sided stone hall and looking out through one of its open sides. The cart and the artisan standing at it fill the lower half of the frame. At the left edge the curved wall of a round tower, and at the right edge one corner pillar, soar up in strong perspective. Far overhead a beam joins them, crossing the frame near its top. The opening between tower and pillar, under the beam, is a single tall empty rectangle of black space full of stars, three times taller than the cart. The hall's other pillars stand behind the camera.

HALL. The tower is <L00_STONE>, solid and unbroken from the floor up to the beam. At the right edge stands <L00_PILLAR>. <L00_BEAM> <L00_OPEN_SIDE> <L00_DOME_INSIDE>

CART. In the middle of the frame stands <MERCHANT_CART>

FIGURES. Exactly two. <ARTISAN mustard-yellow> The artisan stands at the counter, close enough to rest a hand on it, seen from behind. Behind the counter, between the two lanterns, stands <VOID_MERCHANT>

COUNTER. <MERCHANT_GOODS>

LIGHT. The key light is the warm golden glow of the forge inside the hall, out of frame behind the camera on the left: it falls in broad shafts through the haze and lies in warm bands on the tower wall, the floor, the artisan's back and the near side of the cart. Amber from the two lanterns lights the goods and the merchant. <LIGHT_WORKSHOP> <LIGHT_L00> The mood is curious, secret and a little uncanny, but friendly.
```

**`SHOT_L00_05` The Tower of Void Rooms**: the inside of the tower; eight doors on every level, the rune lift as the only way up, and room to grow upwards.

```text
FRAME. Seen from the ground floor of the tower, looking steeply up through a wide-angle lens: the walkways ring the frame, and the open top is in its middle.

TOWER. <L00_TOWER_INSIDE> About a third of the doors are in use: <VOID_DOOR_LIT> The other doors are dark stone slabs with a faint trace of sigils, waiting.

LIFT. Between the second and third levels hovers <RUNE_LIFT>.

FIGURE. Exactly one. <ARTISAN_FAR mustard-yellow> The artisan stands on the lift, rising, small against the tower.

LIGHT. The lit doors are the warm light, amber windows scattered over the three levels. Warm golden light spills in from the hall across the floor; pale blue starlight falls from the open top in soft shafts. Shadows are luminous violet-blue. The mood is ambition and quiet wonder: many small factories at work, and room for many more.
```

**`SHOT_L00_06` The Anvil from Below**: the anvil from its foot, at the moment a Flawless weapon is made; the picture that shows how large the workshop is.

```text
FRAME. An extreme low-angle wide shot with a 16mm lens, in deep focus, sharp from front to back. The camera floats in open space beside the foot of the anvil and looks steeply up along its side. The anvil's flank fills the left two thirds of the frame like a cliff face, narrowing upwards in strong perspective; its base is cut off by the bottom edge of the frame, and far overhead its thick top juts out like an overhanging ledge. The right third of the frame is black space with a dense field of small stars and a faint violet nebula.

ANVIL. A blacksmith's anvil the size of a mountain, of dark blue-grey forged iron in smooth planes, with thin crisp edges worn slightly lighter and many small shallow hammer dents. From the bottom of the frame upwards: a wide heavy base with one great arch between its feet; a narrower waist; then the body swelling out to the overhanging top. Exactly two bronze rings circle the waist, each as tall as a house, each with one thin line of tiny glowing violet marks, too small to make out. <L00_FORGE_HEART>

RIM. On the edge of the top, far above and small with distance, stands the edge of a stone hall: exactly three blue-grey stone pillars with bronze capitals, one face of a lilac glass roof in small fish-scale panes, and a round stone tower at the right end. Each pillar is no taller than a thumbnail in the frame. Beside the nearest pillar, at the very edge, stands one tiny artisan in a mustard-yellow coat and a grey hood, a speck, looking down. Thin veils of fine golden dust fall from the rim, drift down past the camera and fade into the void below.

LIGHT. At this very moment one thin, brilliant beam of white-gold light shoots straight up from the top of the glass roof and out of the frame. The forge-heart is the strongest light near the camera: orange on the iron around it and on the underside of the overhang, fading quickly with distance. The beam and the falling dust give a faint golden glow at the top; cool violet starlight fills everything else. Shadows are luminous violet-blue. Haze thickens with height: the base is dark and sharp, the rim is pale and soft. The mood is awe: an ancient forge at the end of everything.
```

## Selected

All five show the soft stylised look of [Style §2](../../00_Basics/Style.md#2-target-look). Their misses: 12 reads as a model, not as a mountain, with round roof panes and a slab for the horn tip; in 08 the wall is about three artisans high, not five; in 09 the wall's sigil bands read as letters and the artisan is about four and a half heads tall; in 11 the beam is about three artisans high and the gap under the cart's wheels is small; in 10 the blocks are larger and rounder than World tier asks. 01 was replaced by 12, 02 by 08, 03 by 06 and then 09, 04 by 07 and then 11, 05 by 10. Prompts and AI model: [_Concepts/prompts.json](_Concepts/prompts.json).

| 12 The Workshop in the Void | 08 The Threshold of Portals | 09 The Forge Corner at Work |
| --- | --- | --- |
| <img src="_Concepts/L00_Workshop_Art_12_Workshop_in_the_Void.webp" alt="12 The Workshop in the Void" style="max-width:400px; max-height:400px;"> | <img src="_Concepts/L00_Workshop_Art_08_Threshold_of_Portals.webp" alt="08 The Threshold of Portals" style="max-width:400px; max-height:400px;"> | <img src="_Concepts/L00_Workshop_Art_09_Forge_Corner_at_Work.webp" alt="09 The Forge Corner at Work" style="max-width:400px; max-height:400px;"> |

| 11 The Void Merchant's Stall | 10 The Tower of Void Rooms |
| --- | --- |
| <img src="_Concepts/L00_Workshop_Art_11_Void_Merchants_Stall.webp" alt="11 The Void Merchant's Stall" style="max-width:400px; max-height:400px;"> | <img src="_Concepts/L00_Workshop_Art_10_Tower_of_Void_Rooms.webp" alt="10 The Tower of Void Rooms" style="max-width:400px; max-height:400px;"> |
