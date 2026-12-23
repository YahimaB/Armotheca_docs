# The Workshop: Prompts

> Who draws concept art of this place starts from these prompts. Each one stands alone: paste it whole.
> **Style:** [Style](../../../../Art_Direction/00_Basics/Style.md) · **Place:** [L00_Workshop](../../../../GDD/04_Locations/L00_Workshop/L00_Workshop.md) · **Recording results:** [Prompting §2](../../../../Art_Direction/00_Basics/Prompting.md#2-recording-results)
> The style paragraph inside each prompt predates the stylised-realism target of [Style §2](../../../../Art_Direction/00_Basics/Style.md#2-target-look). For a new picture, replace it with the `STYLE` and `NEGATIVE` pieces.

## The Place in Short

- **Feeling:** an ancient forge floating at the end of the universe, where magic is always at work: awe first, home second.
- **Light:** violet rune light and cold starlight from the open void, through haze; the orange glow of the forge-heart rising through the anvil to the bench, and, when a Flawless weapon is made, a beam of white-gold light out of the dome; warm pools of candle and forge light; glowing motes everywhere in the air.
- **Must be recognisable:** a giant anvil of dark iron floating in the void, its top six-sided; on it the six-sided hall of blue-grey stone with glowing sigil bands, under a glass dome on six ribs with an open ring at the top; the bench on a crystal window in the violet rune ring, straight above the rune-caged forge-heart in the anvil's waist; the wall of four rune doors; open sides; the short, broken horn with the ruined Crucible Hall on its drifting tip; the round tower of void-room doors on the heel, built into the hall's east corner and open to the hall, growing upwards without end.
- **Six, not eight:** image models turn a "six-sided" domed hall into an octagonal gazebo. Count the sides and the pillars, say what stands at each corner, make the sides long ("only three sides face us"), and describe the roof as six broad glass faces with one rib per corner: a "dome" with many ribs comes out with eight sides. If it still comes out with eight, give the model the [blockout](L00_Workshop_Blockout.png) as the reference image.
- **Settings:** 16:9, 2K, 4 variants per prompt. Reference image: only the blockout, for 01 (see 01). 02–05 go without one: given the kept 01 picture, Nano Banana edits that picture instead of drawing a new scene. To match a finished 02–05 picture to 01 afterwards, give both pictures and ask to repaint the new one in the materials, colours and light of the 01 picture ([Art](Art/)), keeping its composition.

## 00 The Plan

Shows: where every area of the workshop lies, before any mood. Settle the layout here, then use the chosen plan as the reference image for 01–05.

**Exact plan:** [L00_Workshop_Plan.svg](L00_Workshop_Plan.svg) ([PNG](L00_Workshop_Plan.png)): top view and a section along the anvil's axis, at true scale. Where the prompt below and the plan disagree, the plan wins. The plan is a proposal for [L00_Workshop › Layout](../../../../GDD/04_Locations/L00_Workshop/L00_Workshop.md#layout): the anvil island, the hexagonal hall, the glass dome, the tower on the heel and the Crucible Hall on the broken horn.

The picture has no text on purpose: image models garble labels. Areas are told apart by their colour:

| Colour | Area | What stands there |
| --- | --- | --- |
| Dark iron | Anvil Island: a giant anvil; its top is a hexagon 3 m wider than the hall, whose edges curve smoothly down into the body; a short horn grows out of the west corner, and a broad heel sits at the east corner | Nothing: the hall and the tower stand on it |
| Pale warm grey | Workshop Hall: a hexagon, 36 m corner to corner, flat side north; walls on the north and north-east, the other four sides open | Assembly bench on a crystal window in the brass ring at the centre |
| Lilac | Glass dome over the hall | Six ribs from the corners to a stone ring around an opening above the bench |
| Violet | Threshold of Portals, north wall | Four realm doors |
| Gold | Mailbox Nexus, a free-standing post at the open south side; Merchant's corner, open south-east side | The Mailbox Nexus; the merchant's cart |
| Cyan | East Wing: the Tower of Void Rooms, on the heel, built into the hall's east corner: the north-east wall runs into it, and its wall is open towards the hall, with no door | 14 m across; eight doors round the inner wall on every level, with a flat walkway in front of them; the lift, a see-through rune platform as wide as the open middle, is the only way up; new levels go on top |
| Dull red | Crucible Hall, on the broken-off tip of the horn, ruined until Tier 3 | The Great Crucible |
| Orange | Forge-heart, in the anvil's waist, between the two bronze rings | A molten core in a rune cage; a shaft of its light rises to the crystal window under the bench |

>A clean schematic layout diagram of a fantasy workshop floating in empty space: an axonometric cutaway seen from high above at about 45 degrees, roof left out except for thin outlines. North is at the top. A tidy architectural massing model: simple solid blocks, flat soft shading, thin dark edges, no texture, on a plain dark navy background with a few faint stars.
>
>Everything stands on one giant blacksmith's anvil of dark grey iron, its long axis running from west, on the left, to east, on the right. Its flat top is a hexagon with exactly six edges, one flat edge facing north. The top's edges curve smoothly down into the body, with no ledge, and out of that curve at the west corner grows a short, thick, blunt horn, no longer than a third of the top's width. At the east corner the top narrows into a short, broad, square heel. Below the top the anvil narrows into a waist and widens into a heavy base with four feet.
>
>On the top lies the hall, floor tinted pale warm grey: a regular hexagon like a honeycomb cell, exactly six straight sides and six corners, turned the same way as the anvil's top. Square stone pillars stand at five corners; the sixth, east corner is the tower. At the centre lies a thin brass ring around a small pale-blue disc with one long bench block on it. Only two sides have walls: north, with four tall violet arches; and north-east, plain, running into the tower. The other four sides, south-east, south, south-west and north-west, are open onto the anvil's top and the void; near the middle of the open south side stands one tall, slim gold post. At the open south-east side stands a small cart under a round canopy, tinted gold.
>
>The round tower, tinted cyan, stands on the heel in the hall's east corner, about two fifths as wide as the hall, on the same floor and open towards the hall with no door. It is cut open to show three levels of arched door niches, eight per level, a few lit, with a flat walkway in front of them. Its whole open middle is filled by a round, see-through platform of faint violet light, as wide as the shaft, hanging at the second level; faint glowing rims mark the other levels. No ramp, no stair. The top is open, with the next level outlined faintly above.
>
>The horn is broken near its root: the stump ends in a jagged face with a thin violet line along it, and across a narrow empty gap the broken-off tip floats on its own, slightly tilted, carrying a round dull dark red platform with low broken walls and one large round vessel block at its centre. Nothing crosses the gap.
>
>Inside the anvil's waist a small orange core glows through a cut in its side, and a thin orange line rises from it straight up to the disc under the bench. One small hooded figure stands near the centre for scale: the walls are about five figures high, the hall about twenty figures across. Above the hall, six thin lilac lines rise from the six corners and curve in to a small ring over the bench: the outline of the glass dome.
>
>No text, no labels, no numbers, no letters, no arrows, no legend, no compass, no watermark, no frame or border. Aspect ratio 16:9.

## 01 The Workshop in the Void

Shows: the whole workshop from outside, the hall and the tower on the anvil floating in nothing, at the moment a Flawless weapon is made; the picture that explains the game. The layout follows [00 The Plan](#00-the-plan). Written for Nano Banana: it describes what should be there, because "no X" is often ignored. All prompts from 01 to 05 use this photorealistic style. **Reference image:** [L00_Workshop_Blockout.png](L00_Workshop_Blockout.png), a grey blockout from this prompt's camera, sets the six-sided shape; give it with the prompt, and put this line before the prompt: "Turn this grey blockout into a finished painting. Keep its shapes, proportions and camera exactly; replace every grey surface with the materials described below."

>Photorealistic cinematic matte painting, ultra-detailed, like a frame from a high-budget fantasy film. Dark, rich indigo, blue and violet with warm gold and orange accents, high contrast, sharp focus, subtle film grain.
>
>A colossal blacksmith's anvil, the size of a mountain, floats alone in black space full of stars, with a vast stone hall on its flat top. Seen from the side, from a little above the level of the hall's floor, looking straight at the anvil's long side through a wide-angle lens, so that the anvil's whole outline shows against the stars: the horn points to the left, and the heel with the tower is on the right. The whole anvil fills most of the frame. No people.
>
>The anvil is dark, ancient, weathered iron, scarred and pitted by ages of hammering, its top edges worn to a faint polish, with the classic outline of a blacksmith's anvil seen from the side: a thick top whose edges curve smoothly down into the body, with no ledge; at one end the horn grows out of that curve; at the other end the heel, overhanging, its underside curving down into the waist; a waist pinched in the middle and circled by two bronze rings with glowing sigils; and at the bottom a wide, heavy base, wider than the waist, standing on four feet with an arch between them. Golden dust pours off its edges into the void. Its top is cut flat into the same six-sided shape as the hall, only a few steps wider on every side, so the anvil's six straight edges run alongside the hall's six sides. From one corner juts the horn; from the opposite corner the top narrows into a short, broad, square heel that carries the tower.
>
>The horn is short, thick and blunt, no longer than a third of the hall's width, bare iron with no path or bridge. Near its root it has snapped clean through: the stump ends in a jagged face edged with a thin line of violet sigils. A few metres beyond, across an empty gap with iron fragments hanging in it, floats the broken-off tip, the same dark iron and the same curve, tilted down and drifting away. On it stands the ruined Crucible Hall: roofless round walls of dark red-brown stone fallen to jagged stumps, and at its centre a great crucible of black iron, cold and dark. Nothing there glows.
>
>The hall is wide and low, with exactly six sides, like a honeycomb cell. Each side is long, about as long as the hall is tall up to the top of its roof, so only three sides face us. It is held up by exactly five massive Gothic pillars of blue-grey stone, with glowing violet sigil panels and faceted bronze capitals, one at each of five corners; the sixth corner, on the right, is the tower. Between two neighbouring pillars there is one wide opening and nothing else, no extra columns. A carved beam with glowing sigils runs from corner to corner. The far wall holds four pointed arches a third as tall as the wall: lime, orange, violet, and one dark and closed. The sides facing us are open, with no wall, so we look straight into the hall and see the four glowing arches on the far wall. The floor is worn, glossy flagstone and almost empty. At its centre stands one long oak bench, tiny against the hall, on a round crystal window ringed with glowing violet sigils. Near the front edge, in the middle, stands the mailbox: a slim, straight brass post as tall as a door, with a round glass hatch on top.
>
>The roof is a six-faced glass vault, like the roof of a hexagonal lantern. Exactly six thick stone-and-iron ribs with glowing sigil channels, one rising from each corner, curve up to a round stone ring at the top; there are no other ribs. Between each pair of ribs lies one broad, gently bulging triangle of translucent lilac glass, as wide at its base as the whole side below it, made of small scale-like panes with gold-glinting leading. From outside the roof reads as six big faces.
>
>The tower stands on the heel in the hall's right-hand corner: round, of blue-grey stone, narrower than the hall and lower than the dome, with violet sigil bands and Gothic windows on three levels, a few glowing cyan. The hall's wall runs straight into it, and towards the hall it opens in one wide, tall arch. Its top ends in a stone collar, with loose stone blocks floating above it in a ring of violet light.
>
>In the middle of the anvil's waist, between the two bronze rings and seen through a wide crack facing us, burns the forge-heart: a sphere of white-orange molten metal in a cage of dark iron and violet sigils, its light running out through the cracks of the waist like veins of fire. The light rises up a shaft through the anvil and the crystal window under the bench, and at this very moment bursts out of the dome's open top as a single brilliant beam of white-gold light shooting into space, lighting the dome from inside.
>
>The beam is the brightest light, and the forge-heart is the only orange one. Warm golden light falls on the left of the hall and the horn; the right side and the tower stay cool violet. Shadows are deep violet-blue, not black. The mood is awe and pride, with one wound: an ancient forge at the end of everything, whole except for its broken horn.
>
>Photorealistic materials, ray-traced reflections, volumetric light, atmospheric depth. Sigils are simple repeating circles, dots and strokes, never letters. Not a cartoon, not stylized, not a toy, not a miniature, not isometric, not a fairy-tale castle, no outlines. No text, no watermark, no frame. Aspect ratio 16:9.

**Kept** (Nano Banana, with the blockout as reference):

![01 The Workshop in the Void](Art/L00_Workshop_Art_01_Workshop_in_the_Void.jpg)

## 02 The Threshold of Portals

Shows: the spectacle of the workshop: four doors, four worlds, in the straight north wall of the hexagonal hall. The layout follows [00 The Plan](#00-the-plan). Written for Nano Banana, in the same photorealistic style as 01.

>Photorealistic cinematic matte painting, ultra-detailed, like a frame from a high-budget fantasy film. Dark, rich indigo, blue and violet with warm gold, lime and orange accents, high contrast, sharp focus, subtle film grain.
>
>A symmetrical, slightly low-angle view inside a vast six-sided stone hall, looking straight at one wall: ancient blue-grey stone, eighteen metres long and nine high, built of small weathered blocks with bands of glowing violet sigils. A massive Gothic corner pillar with a glowing violet sigil panel and a faceted bronze capital stands at each end. Beyond the left pillar the hall is open to the stars; beyond the right pillar the next wall turns back towards us at the wide angle of a hexagon. A carved beam with glowing sigils runs along the top of the wall, and above it, at the top of the frame, the inside of a curved glass dome rises on thick stone-and-iron ribs: translucent lilac glass made of small rounded panes overlapping like fish scales, with gold-glinting leading, not Gothic window tracery, stars faintly showing through.
>
>Four pointed stone arches stand side by side in the middle of the wall, a third of its height, with dark iron bands and deep-cut sigils burning from inside. Under each hangs a surface like slowly rippling water showing a real place: a black-green forest in sickly lime light; a volcanic chasm with a river of orange lava; floating indigo rocks below a broken moon with golden rings. The fourth is closed: dark stone, its sigils a faint trace, a small brass plaque on its frame.
>
>Before the second arch stands a small sturdy artisan, about six heads tall, in a pointed grey hood, a short crimson coat, a broad leather belt with hammer and tongs, grey trousers and heavy brown boots, seen from behind, one hand raised against the light. The arch is one and a half times the artisan's height; the wall towers far above. A wind from the doors pulls at the hood and coat. Beside each arch stands a shallow wooden basket with iron bands; one holds ore that still smokes.
>
>The floor is worn, glossy flagstone. Glowing lines cut into it run from each arch towards a round window of clear crystal set flush into the floor at the centre of the hall, ringed with glowing violet sigils, with a faint orange glow deep below it; each line glows in the colour of its door. Motes of each world's light drift out through the arches.
>
>The arches are the light: lime, orange and violet spill across the glossy floor and draw a bright rim around the figure. Warm golden sunlight falls in from the open left side onto the left pillar and the floor. The rest of the hall is dark and violet-blue. Shadows are deep violet-blue, not black. The mood is a held breath before a journey; the air hums with power.
>
>Photorealistic materials, ray-traced reflections, volumetric light, atmospheric depth. Sigils are simple repeating circles, dots and strokes, never letters. Not a cartoon, not stylized, not a toy, not a miniature, not isometric, no outlines. No text, no watermark, no frame. Aspect ratio 16:9.

**Kept** (Nano Banana, no reference image; made before the glass and crystal-window lines were sharpened, see `Art/prompts.json`):

![02 The Threshold of Portals](Art/L00_Workshop_Art_02_Threshold_of_Portals.webp)

## 03 The Forge Corner at Work

Shows: craft at close range: heat, weight, and magic forged into metal. The metal stations stand along the hall's north-east wall, between the corner pillar beside the portals and the tower; the plan leaves them out to keep its detail low. Written for Nano Banana, in the same photorealistic style as 01.

>Photorealistic cinematic matte painting, ultra-detailed, like a frame from a high-budget fantasy film. Dark, rich indigo and violet with strong orange and gold from the forge, high contrast, sharp focus, subtle film grain.
>
>A medium shot of the metal stations along one wall of a vast six-sided stone hall, during work. A small sturdy artisan, about six heads tall, in a pointed grey hood, a short forest-green coat, a broad leather belt with hammer and tongs, grey trousers and heavy brown boots, seen from the side, brings a hammer down on a glowing orange blade on a heavy anvil. Inside the hood there is only darkness, two round, warm glowing eyes and a small friendly smile drawn as one soft curved line.
>
>Behind the anvil rises a squat smelting forge of rounded blue-grey stone carved with sigils, under a heavy iron hood, white-orange heat in its mouth. Big leather bellows in an oak frame rise and fall by themselves. On the left stands a stone basin of dark water with a faint violet glow deep inside and steam curling above it. Tongs, hammers and half-finished hilts hang on an oak rail with brass hooks. The anvil is dark except for its face, bright from striking.
>
>The stations stand against a high wall of ancient blue-grey stone, built of small weathered blocks with bands of glowing violet sigils. At the left end of the wall rises a massive Gothic corner pillar with a glowing violet sigil panel and a faceted bronze capital; past it, out of focus, lime and orange light spills from tall rune doors on the next wall. At the right end the wall runs straight into a round stone tower, open towards the hall in one wide, tall arch, with violet and cyan light deep inside. High above, the curved glass dome shows at the top of the frame on thick stone-and-iron ribs: translucent lilac glass made of small rounded panes overlapping like fish scales, with gold-glinting leading, stars faintly showing through.
>
>At the moment of the strike a line of violet sigils flares along the blade. Sparks leave it in one clear fan of gold, and a few turn violet and hang in the air as tiny sigils before they fade.
>
>The forge is the key light: strong orange from behind and to the left, drawing long warm edges on iron, wood and the artisan's coat. Cool violet from the sigils and the tower's arch, and pale starlight through the glass, fill the shade on the right. Shadows are deep violet-blue, not black. The mood is concentrated, hot and charged, as if every strike seals something.
>
>Photorealistic materials, ray-traced reflections, volumetric light, atmospheric depth. Sigils are simple repeating circles, dots and strokes, never letters. Not a cartoon, not stylized, not a toy, not a miniature, not isometric, no outlines. No text, no watermark, no frame. Aspect ratio 16:9.

**Kept** (Nano Banana, no reference image, then one edit of the result for the rune doors and the roof, see `Art/prompts.json`):

![03 The Forge Corner at Work](Art/L00_Workshop_Art_03_Forge_Corner_at_Work.jpg)

## 04 The Void Merchant's Stall

Shows: the small shop that brings strange goods into the hall, at its open south-east side as in [00 The Plan](#00-the-plan). Written for Nano Banana, in the same photorealistic style as 01.

>Photorealistic cinematic matte painting, ultra-detailed, like a frame from a high-budget fantasy film. Dark, rich indigo and violet with warm amber and gold accents, high contrast, sharp focus, subtle film grain.
>
>A medium-wide view of a small travelling market stall at one open side of a vast six-sided stone hall, as if it had grown there overnight, between the curved blue-grey stone wall of a round tower on the left and a massive Gothic corner pillar with a glowing violet sigil panel and a faceted bronze capital on the right. Between the tower and the pillar there is nothing, no wall, arch or vault: just behind the stall the flagstones end at a flat strip of worn dark iron, level with the floor and three metres wide, and beyond its straight, polished edge lies black space full of stars, with golden dust drifting off the edge.
>
>The stall is an old, crooked oak cart with a round canopy of deep indigo cloth embroidered with golden rings and stars; it hovers a hand's breadth above the floor, casting a soft violet glow beneath it. A small sturdy artisan, about six heads tall, in a pointed grey hood, a short mustard-yellow coat, a broad leather belt with hammer and tongs, grey trousers and heavy brown boots leans over the counter, half turned away from us; inside the hood there is only darkness and the warm glow of two round eyes.
>
>Behind the counter waits the merchant: a tall, narrow, stooped figure in a wide midnight-blue coat with countless small pockets. Under a broad hat there is only darkness and three calm, pale golden eyes. Its long gloved hands rest on brass scales that weigh nothing visible, yet tilt.
>
>The goods are few, each in its own place: a tray of three raw ores glinting cyan and violet, floating a finger's width above it; a bundle of dark timber tied with rope; a finished blade on red cloth; a brass cage with an open door where a small pot-bellied red imp with ember eyes sits dangling its legs. A large hourglass of luminous violet sand stands at the counter's edge, nearly run through; its sand falls upwards.
>
>Two lanterns of warm amber light hang from the canopy over the goods. The inside of the canopy is a real piece of night sky with slowly turning stars, a few drifting out over the edge into the void. High above, the curved glass roof of the hall fills the top of the frame: broad, gently curved faces of translucent lilac glass made of small rounded panes overlapping like fish scales, between two thick stone-and-iron ribs far apart. Shadows are deep violet-blue, not black. The mood is curious, secret and a little uncanny, but friendly.
>
>Photorealistic materials, ray-traced reflections, volumetric light, atmospheric depth. Sigils are simple repeating circles, dots and strokes, never letters. Not a cartoon, not stylized, not a toy, not a miniature, not isometric, no outlines. No text, no watermark, no frame. Aspect ratio 16:9.

**Kept** (Nano Banana, no reference image, then one edit of the result for the open edge, the hood and the roof; the first picture was made before those lines were corrected here, see `Art/prompts.json`):

![04 The Void Merchant's Stall](Art/L00_Workshop_Art_04_Void_Merchants_Stall.webp)

## 05 The Tower of Void Rooms

Shows: the inside of the tower on the anvil's heel where the doors to void rooms go: eight doors on every level, the rune lift as the only way up, and room to grow upwards. The layout follows [00 The Plan](#00-the-plan). Written for Nano Banana, in the same photorealistic style as 01.

>Photorealistic cinematic matte painting, ultra-detailed, like a frame from a high-budget fantasy film. Dark, rich indigo, blue and violet with warm amber and cyan accents, high contrast, sharp focus, subtle film grain.
>
>The inside of a round stone tower, fourteen metres across, seen from its ground floor looking steeply up through a wide-angle lens. At the bottom edge of the frame the wall opens at ground level in one wide, tall arch straight onto a vast hall, with no door, and warm golden light spills in across the floor.
>
>The wall is ancient blue-grey stone with bands of glowing violet sigils, rising in three levels five metres apart. On every level eight tall arched door frames of stone, iron and brass stand evenly round the wall, each one and a half times a person's height. In front of them a flat stone walkway, two people wide, rings the wall, with a faint glowing rim on its inner edge. Nothing joins the levels: the walkways are flat rings one above another, with open air between them.
>
>About a third of the doors are in use: their surfaces are clear like glass, each showing a different small room hanging in the dark, a busy little workshop lit by amber lanterns, where small pot-bellied red imps with ember eyes carry ingots and blades. The other doors are dark stone arches with a faint trace of sigils, waiting.
>
>The whole open middle is filled by the lift: a round platform of see-through violet light with a ring of glowing sigils, its edge meeting the walkway. It hovers between the second and third levels. On it stands a small sturdy artisan, about six heads tall, in a pointed grey hood, a short mustard-yellow coat, a broad leather belt with hammer and tongs, grey trousers and heavy brown boots, rising, small against the tower. Inside the hood there is only darkness and two warm glowing eyes.
>
>Above the third level the tower is open and unfinished: loose stone blocks hang still in a ring, and the outline of a fourth level with its eight door frames is drawn faintly in glowing violet lines against the sky. Above it, black space and simple stars.
>
>The lit doors are the warm light, a ring of amber windows on every level. Pale blue starlight falls from the open top in soft shafts. The lift casts violet light onto the walkways around it. Shadows are deep violet-blue, not black. The mood is ambition and quiet wonder: many small factories at work, and room for many more.
>
>Photorealistic materials, ray-traced reflections, volumetric light, atmospheric depth. Sigils are simple repeating circles, dots and strokes, never letters. Not a cartoon, not stylized, not a toy, not a miniature, not isometric, no outlines. No text, no watermark, no frame. Aspect ratio 16:9.

**Kept** (Nano Banana, no reference image, then three edits of the result for the lift, the arch and the doors, see `Art/prompts.json`). Where it differs, the text wins: a waiting door is a single stone slab with no seam down the middle, and the imps are pot-bellied.

![05 The Tower of Void Rooms](Art/L00_Workshop_Art_05_Tower_of_Void_Rooms.webp)
