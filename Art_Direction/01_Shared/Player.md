# Player

> The look of the artisan every player controls, for whoever draws, models or prompts it.
> **Entity:** [E_Player](../../GDD/03_Entities/Player/E_Player/E_Player.md) · **Family rules:** [Characters and Creatures](../00_Basics/Characters_and_Creatures.md) · **Look and tiers:** [Style §2](../00_Basics/Style.md#2-target-look) · **Budgets:** [3D Modeling Guidelines](../../Guidelines/Modeling_Guidelines.md)

## Look

A mysterious hooded artisan: a weapon-smith from a magical workshop that floats between worlds. The face is hidden in the hood's darkness, where only two glowing eyes and a small crooked smile float, giving a cozy, mischievous personality. Hand tier, with the proportions of an artisan ([Characters and Creatures §2](../00_Basics/Characters_and_Creatures.md#2-families)). The forge identity comes from the tools on the belt; there is no smith's apron. Two builds wear the same costume: a man's, with broad shoulders and a straight torso, and a woman's, with slightly narrower shoulders and a defined waist.

- **Hood:** thick heather-grey felted wool ending in a short point, sewn to a short shoulder cape (a medieval gugel) with a laced front and a small bow at the throat.
- **Face:** the hood opening is flat black, with pale-gold glowing eyes and a glowing smile, the only glowing elements on the character.
- **Coat:** hip-length cobalt-blue linen canvas, heavy and rough with a coarse visible weave, in a few large folds, closed by black leather straps with iron hook clasps. The coat is the per-player accent colour; the grey hood and the leather stay shared.
- **Belt:** broad dark-brown leather with a large brass buckle, carrying a hammer, tongs and chisel on the right hip and a honey-brown satchel on the left.
- **Legs:** dark grey linen canvas trousers tucked into chunky brown leather boots with blue-grey iron toe caps.

**Palette**, most dominant first: <span style="color:#3A4A61;">■</span> `#3A4A61` <span style="color:#858087;">■</span> `#858087` <span style="color:#4C4240;">■</span> `#4C4240` <span style="color:#50332B;">■</span> `#50332B` <span style="color:#975C24;">■</span> `#975C24` <span style="color:#785E47;">■</span> `#785E47` <span style="color:#64697C;">■</span> `#64697C` <span style="color:#C89B7E;">■</span> `#C89B7E` <span style="color:#DBBB8A;">■</span> `#DBBB8A` <span style="color:#010005;">■</span> `#010005`

## Model Must Have

- Clear colour blocking: only the coat accent changes per player, so four players read apart at a glance ([GC_1](../00_Basics/References/Goblin_Cleanup/GC_1.jpg)).
- Hands slightly oversized so held items read.
- The artisan proportions and clean surfaces of the Look.
- One material and one texture set per part (today belt, boot, hand, hood, jacket, pouch and trousers), each on its own 0–1 UV in the first channel, `UV_Object` ([Modeling Guidelines §6](../../Guidelines/Modeling_Guidelines.md#materials-and-reuse)). No shared atlas: it reaches only 780 px/m, under the 1024 px/m a player character needs.
- Detail of cloth and leather, where a part has any, is baked into the part's own maps. No tiling detail maps in Unity.

## Prompt Pieces

**`PLAYER`**: the full character for a concept or a reference sheet. In a scene, use the short [`ARTISAN`](../00_Basics/Characters_and_Creatures.md#3-prompt-pieces) piece instead. Change only `cobalt-blue` for another player (`forest-green`, `crimson`, `mustard-yellow`), and keep one of the two builds.

```text
A mysterious hooded artisan, a weapon-smith from a magical workshop that floats between worlds. Full-body three-quarter front view, standing in a relaxed, confident pose with one hand resting on the belt. A single character alone in the frame.

Face: the character has no visible face. The opening of the hood is filled with flat, pure black darkness, with no skin, hair, nose or ears. Floating in this darkness are two large, rounded, softly glowing pale-gold eyes and a small, friendly glowing smile, a single soft curved line.

Hood and cape: a deep hood of thick heather-grey felted wool, stiff enough that its thick rim keeps the inside in complete shadow. The hood ends in a short point that stays close to the back of the head. It is sewn to a short shoulder cape of the same wool, in the style of a medieval gugel. The cape lies only on top of the shoulders and ends exactly at the shoulder points. It closes down the chest with four large cross-laces of dark cord and a small tied bow at the throat.

Coat: a fitted long-sleeve work coat of deep cobalt-blue linen canvas: a heavy, rough, matte cloth in a coarse plain weave of thick, slightly uneven threads, clearly visible over the whole coat, with a few large heavy folds at the elbows and waist and thick turned cuffs and hem, closed down the front by exactly three thick black leather straps with dark iron hook clasps, all of them above the belt. The coat is short: its hem lies just below the belt, at the hips, and the trousers are visible from the hips down. The sleeves end at the wrists in a wide cuff band, and the whole hand is visible.

Belt: a broad dark-brown leather belt, about a hand wide, with a large brass buckle, worn over the coat. On it hang a small forging hammer in a leather loop at the right hip, a pair of iron tongs and a chisel in a tool sheath beside it, and a sturdy honey-brown leather satchel with a brass clasp on the left hip.

Hands: large, sturdy human hands with warm-toned skin and short nails.

Lower body: dark grey linen canvas trousers, of the same heavy, rough cloth with the same coarse weave, tucked into big heavy brown leather boots with blue-grey iron toe caps.

Build: <a man, with broad shoulders and a straight, solid torso | a woman, with slightly narrower shoulders, a defined waist and hips, and the same height, hands and boots>.

Proportions: a sturdy adult six heads tall counting the hood, with broad round shoulders and long strong legs: the belt sits at half the figure's height, and the legs from hip to sole are as long as the torso and head together. Oversized hands and boots that read clearly from a distance. Every hem, strap and boot top has visible thickness and catches a thin line of light on its edge. The eyes and smile are the only glowing elements. The inside of the hood stays in complete darkness.
```

## Known Failures

- The figure comes out four heads tall, like a gnome, or grows a beard → never call the artisan small, heavy-set or barrel-chested; write `a sturdy adult six heads tall` and `the belt sits at half the figure's height`. The pieces ask for six heads to land at five and a half.
- The figure comes out slim, like a mannequin among chunky props → don't write `slim` or `natural proportions`; keep `sturdy`, `broad round shoulders` and the thick gear.
- The teeth read as creepy → keep the smile as `a single soft curved line`, with no teeth.
- A human face or chin appears inside the hood → repeat `the hood opening shows only flat black darkness; no skin, nose, chin or hair is visible`.
- The hood tip grows into a long tail → `the hood ends in a short point that stays close to the back of the head`.
- The cape drapes down the sides of the shoulders or over the upper arms → `the cape lies only on top of the shoulders and ends exactly at the shoulder points`.
- The coat grows to the thighs or knees → `its hem lies just below the belt, at the hips, and the trousers are visible from the hips down`, with all three straps above the belt. It still reaches the top of the thighs, as in 05 and 06.
- Hands vanish inside the sleeves → `the sleeves end at the wrists and the whole hand is visible`.

## Selected

Both show the soft stylised look of [Style §2](../00_Basics/Style.md#2-target-look). Their misses: the coat's hem reaches the top of the thighs instead of ending at the hips, and the man is about five heads tall. 05 and 06 are 03 and 04 with the coat and trousers edited to rough linen canvas; 01 and 02 were replaced by 03 and 04. Prompts and AI model: [_Concepts/prompts.json](_Concepts/prompts.json).

| 05 Male | 06 Female |
| --- | --- |
| <img src="_Concepts/E_Player_Art_05_Male.webp" alt="05 Male" style="max-width:400px; max-height:400px;"> | <img src="_Concepts/E_Player_Art_06_Female.webp" alt="06 Female" style="max-width:400px; max-height:400px;"> |

07 and 08 are the design sheets the model's parts were built from, made before the soft stylised look. They are valid for the list and build of the parts only, not for the look, the cloth or the pose. Their requests were not recorded.

| 07 Dressed front | 08 Parts sheet |
| --- | --- |
| <img src="_Concepts/E_Player_Art_07_Dressed_Front.jpg" alt="07 Dressed front" style="max-width:400px; max-height:400px;"> | <img src="_Concepts/E_Player_Art_08_Parts_Sheet.jpg" alt="08 Parts sheet" style="max-width:400px; max-height:400px;"> |
