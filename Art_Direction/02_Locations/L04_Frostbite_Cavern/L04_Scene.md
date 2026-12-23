# Frostbite Cavern: Scene

> The look of the realm of ice, for whoever draws, builds or prompts it.
> **Place:** [L04_Frostbite_Cavern](../../../GDD/04_Locations/L04_Frostbite_Cavern/L04_Frostbite_Cavern.md) · **Mobs:** [L04_Mobs](L04_Mobs.md) · **Props:** [L04_Props](L04_Props.md) · **Look:** [Style](../../00_Basics/Style.md) · **Building a prompt:** [Prompting §3](../../00_Basics/Prompting.md#3-building-a-prompt)

## In Short

| | |
|---|---|
| **Feeling** | Holding your breath: a cold so old that sound has frozen too |
| **World colours** | Deep blue ice, snow, black rock |
| **Light** | Glacier cyan `#4FD8F0` through the ice / ember `#FFB066` from what people brought |
| **Shadows and air** | Deep glacier-blue shadows; fine snow without wind, breath, ice dust in layers |
| **The one spectacle** | A cathedral of ice with something huge frozen in its wall |
| **Must be recognisable** | Cathedral arches of blue ice, black rock, breath in the air, something huge in the wall |

## Prompt Pieces

**`PLACE_L04`**

```text
An ice cave as high as a cathedral: thick ribs of deep blue ice arch from both sides and meet far above like the vault of a nave. Between them lie walls of clear ice, smooth as glass at the bottom and cracked in big soft facets above. The floor is wind-blown snow over black rock, with one narrow trodden path.
```

**`LIGHT_L04`**

```text
Cyan daylight seeps through the ice from outside and makes the ribs glow from inside. Every warm light is small and was brought by people: a fire, a torch, the portal. Where the two meet, edges are half warm and half cold. Shadows are deep glacier blue, never neutral black. Fine snow falls without wind, and breath hangs in the air.
```

## Key Shots

Each shot is the subject of one picture. Replace every `<NAME>` with the piece of that name: [`ARTISAN`](../../00_Basics/Characters_and_Creatures.md#3-prompt-pieces) in the given coat colour, [`EXIT_PORTAL` and `AETHER_CHUTE`](../../01_Shared/Realm_Props.md), `MOB_` pieces from [L04_Mobs](L04_Mobs.md), `NODE_` pieces from [L04_Props](L04_Props.md).

**`SHOT_L04_01` The Cathedral of Ice**: the arrival and the spectacle; scale, silence and a shape in the wall.

```text
A monumental wide view into the cave, seen from behind <ARTISAN crimson>, who stands very small in the lower middle and has just stepped off a round stone platform. At the left stands <EXIT_PORTAL> with snow on its top. <AETHER_CHUTE> Long icicles hang from it. Behind the ice of the far wall lies an enormous dark shape: the curve of a spine, a folded wing, a closed eye as high as the figure. It is clear enough to be seen and blurred enough to be doubted. The portal throws one long warm reflection across the floor. The mood is sacred, still and watchful.
```

**`SHOT_L04_02` The Camp at the Glacial Vein**: gathering; warmth as the most precious thing.

```text
A medium shot of a small resting place. <ARTISAN mustard-yellow> breaks a piece of ore with a heavy pickaxe out of <NODE_GLACIAL_VEIN>; <ARTISAN cobalt-blue> crouches at a small fire in an iron bowl and warms both hands. Beside the fire stand an oak sledge with iron runners, a rolled blanket, a kettle and a half-full crate of ore; the sledge track leads off into the dark. Two lights share the picture: the cold cyan of the vein on the right and the small amber fire on the left. Steam and breath drift through the light. The mood is intimate, brave and quiet.
```

**`SHOT_L04_03` The Corridor of Wraiths**: the deep grounds; something moves behind the ice.

```text
A view down a long, narrow corridor of ice. <ARTISAN forest-green> stands in the middle distance, seen from behind, with a burning sword that is the only warm light far and wide. The walls are high, smooth and half transparent; in them, at regular distances, stand frozen figures in old armour, only as dark outlines. Long curved icicles hang from the ceiling like the pipes of an organ. The floor is mirror-smooth and reflects everything. From the far end comes, already in its dash, <MOB_FROST_WRAITH> In the reflection on the ice, there are two of them. The mood is eerie, elegant and tense.
```

**`SHOT_L04_04` The Arena of the Frost Wyrm**: the spectacle; what was in the wall.

```text
An epic low-angle view in a gigantic round hall of ice. The far wall has just burst: man-high blocks of blue ice hang in the air and fall. <ARTISAN cobalt-blue> stands tiny in the foreground behind a stone pillar, seen from behind, with a small torch in one hand. Out of the opening coils <MOB_FROST_WYRM> Its tail has just swept a clean half circle into the snow. White daylight falls through the broken wall behind it and turns the snow dust into glowing clouds. The mood is majestic, terrible and beautiful.
```
