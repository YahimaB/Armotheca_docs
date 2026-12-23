# VFX and UI

> Who animates magic or draws interface for *Armotheca* follows this, so that effects and screens belong to the same workshop as the world.
> **Map:** [_Art_Map](../_Art_Map.md) · **Colours and glow:** [Colour and Light](Colour_and_Light.md) · **UI structure:** [UI Composition](../../Guidelines/UI_Composition.md) · **Screens:** [_UI_Flow](../../GDD/05_UI/_UI_Flow.md)

## 1. Magic in Motion

- **Gather, release, linger.** Every effect draws inward first, happens fast, and leaves something behind: an ember, a ring on the floor, dust in the light.
- **Slow at rest, sudden in use.** Idle magic breathes at about one cycle in four seconds. Used magic is over in less than half a second.
- **Big shapes, few particles.** One clear ring says more than a hundred sparks. Sparks are the last 10%.
- **Danger has its own language.** Ground warnings are flat, hard-edged and red-orange in every realm, and no friendly effect looks like that.
- **Reward goes up, danger comes down or across.** Gold, levels and finished weapons rise; attacks fall or sweep.
- Effects stay stylised whatever they touch: they are Hand tier ([Style §2](Style.md#2-target-look)), in the [element colours](Colour_and_Light.md#3-element-colours) and volumes of the [glow budget](Colour_and_Light.md#5-glow-budget).

## 2. Interface

The interface belongs to the workshop: ink on warm parchment, dark iron frames, brass for what can be pressed. It stays quieter than the world behind it.

- Element colours only for elements. Brass for actions, parchment for text, red only for loss and danger.
- Signs in the world are short: a name, and one line below it.
- In the white-block build, panels are dark slate with warm text and amber accents. These values stay until the final look is designed.

## 3. Prompt Pieces

**`VFX`**

```text
The magic effect is one big, clear shape with few particles: it <gathers | bursts | lingers> as <a ring | a fan | a column | a swirl> of <element glow>, and lights the surfaces around it.
```

**`UI`**

```text
Game interface in the style of an old workshop: dark ink on warm parchment panels, thin dark iron frames, brass for buttons and handles. Calm and flat, with no glow except small element icons.
```

## 4. Open Questions

- UI visual style in detail: fonts, frames and icon style are not designed yet; they go in §2.
