---
id: M_Processing_Mini_Game
type: mechanic
system: Processing
status: Draft
---

# Processing Mini-Game (Strikes)

> **System:** [_Processing_System](_Processing_System.md) · **Technical:** [_Processing_Module › Strikes](../../../Technical_Design/Processing/_Processing_Module.md#strikes), [_Interaction_Module › Struck Holds](../../../Technical_Design/Interaction/_Interaction_Module.md#struck-holds)

## Summary

A component is made in a few strikes. Holding the button raises the hammer, letting go strikes, and how well the moment was chosen sets the component's Quality. Whoever just keeps holding skips it.

**Contents:** [A Strike](#a-strike) · [What a Strike Gives](#what-a-strike-gives) · [Skipping It](#skipping-it) · [Interruptions](#interruptions)

## A Strike

- **Only the making of a component has a timing,** because only components have Quality. Every other job is a plain hold or runs alone, and so are working a modifier in and joining a weapon.
- **It is the same at all three stations** that make components: a strike at the Rune Anvil, a cut at the Carving Spindle, a binding at the Spirit Stand. They differ only in their pace.
- **Holding raises the hammer.** A bar fills while the button is down, and on it a zone is marked ([UI_Timing_Bar](../../05_UI/Hud/UI_Timing_Bar.md)).
- **Letting go strikes.** The next strike begins with the next hold.
- **After the last strike the component is done.** A component always takes the same number of strikes.

It is never a full-screen puzzle and never pauses the game. It is how hands make a component better than a helper can ([Vision › Locked Constraints](../../00_Overview/Vision.md#locked-constraints)).

## What a Strike Gives

Every component starts at the same Quality, and each strike changes it.

| Strike | When | Quality |
| --- | --- | --- |
| Perfect | Let go inside the narrow zone | Goes up a lot |
| Good | Let go close beside it | Goes up a little |
| Off-beat | Let go anywhere else once the hammer is up | Goes down |
| Plain | Not let go at all: the bar fills and the hammer falls by itself | Stays as it is |

- **Letting go early is no strike.** Until the hammer is up, the player just puts it down again, and nothing is lost.
- **Which tier comes out** ([M_Quality › Quality Tiers](../Crafting/M_Quality.md#quality-tiers)): Standard with plain strikes only, Masterwork with good ones, Flawless when every strike is perfect, and Crude when every one is off-beat.
- **A botched strike never destroys material.**

## Skipping It

Keeping the button down is the skip: the plain strikes follow one another by themselves. So nobody has to play the timing, and it needs no setting.

## Interruptions

- **The strikes that were made stay** with the job, as all work that was let go does ([M_Material_Processing › Alone or by Hand](M_Material_Processing.md#alone-or-by-hand)). Another player can make the next one.
- **Only the button strikes.** A roll, a screen that opens or walking out of reach ends the hold and puts the hammer down.
- **One player strikes at a time.**

## Tunable Parameters

Values: [Processing › Strikes](../../06_Balancing/Processing.md#strikes); how long all strikes of a component take together: [Stations](../../06_Balancing/Processing.md#stations)

| Parameter | Meaning |
| --- | --- |
| Strikes | How many one component takes |
| Base Quality | What a component has before the first strike |
| Change per strike | What each kind of strike adds or takes |
| Zones | Which part of the bar is Perfect and Good, and from where on letting go is a strike |

## Feedback

The bar names each strike as it falls: Perfect, Good, Off-beat.

## UI

- [UI_Timing_Bar](../../05_UI/Hud/UI_Timing_Bar.md)

## Dependencies

- [M_Continuous_Interaction](../Interaction/M_Continuous_Interaction.md): the hold it is part of.
- [M_Quality](../Crafting/M_Quality.md): the tiers.
- [M_Material_Processing](M_Material_Processing.md): the three stations that make components.

## Used By

- [F02_Weapon_Crafting](../../01_Features/F02_Weapon_Crafting.md)

## Waits for Later Steps

- **Imps:** a station worked by an imp makes plain strikes only, so its components are Standard. With Transport.
- **The pose, the sound and the sparks of a strike:** with the art and with Feedback.

## Open Questions

- Should raw materials have their own quality that caps the result, or is quality purely a product of player skill?
