---
id: M_Processing_Mini_Game
type: mechanic
system: Processing
status: Draft
---

# Processing Mini-Games

> **System:** [_Processing_System](_Processing_System.md) · **Technical:** [_Processing_Module › Work Steps](../../../Technical_Design/Processing/_Processing_Module.md#work-steps)

## Summary

Optional, lightweight timing interactions at stations that set a component's Quality.

**Contents:** [The Timing](#the-timing) · [What the Timing Gives](#what-the-timing-gives)

## The Timing

A timing is a short rhythmic interaction while a player works a station. It is never a full-screen puzzle and never pauses the game. It is how hands make a component better than a helper can.

### What Has a Timing

Only the making of a component has a timing, because only components have Quality. Every other job is a plain hold or runs alone. Working a modifier into a component is a plain hold as well, and leaves its Quality as it is.

### The Two Timings

- **Strikes and cuts,** for a Blade at the Rune Anvil and for a Hilt or a shaft at the Carving Spindle. A sweeping cursor crosses a target zone for a series of strikes or cuts. Each one is Perfect, Good or Off-beat and adjusts Quality from a base value.
- **Holding the spirit,** for a Core at the Spirit Stand. The essence struggles in its cage of wire. Holding the button tightens the cage, letting go loosens it, and the player keeps it inside the sweet-spot zone for a set time.

## What the Timing Gives

### Playing It Well

Playing the timing well lets players reach **Masterwork** and **Flawless**. What each tier of Quality is good for: [M_Quality](../Crafting/M_Quality.md). The final Quality always stays inside the range of Quality.

### Skipping It

A player who skips the timing, or has accessibility aids on, still completes the station and gets a **Standard** component.

### Failing It

A botched timing never destroys materials. It gives a Crude or a Standard component.

### Imps

Only hands play the timing. A station worked by an imp gives the same Standard component as a player who skips the timing ([M_Material_Processing › Hands and Helpers](M_Material_Processing.md#hands-and-helpers)).

## Player Input

Timed presses during the station's continuous interaction.

## Tunable Parameters

Values: [Processing › Anvil Strike](../../06_Balancing/Processing.md#anvil-strike), [Processing › Carving](../../06_Balancing/Processing.md#carving), [Processing › Holding the Spirit](../../06_Balancing/Processing.md#holding-the-spirit), [Processing › Accessibility](../../06_Balancing/Processing.md#accessibility)

## UI

- Timing bar and gauge: [_UI_Flow › Built Without a Doc](../../05_UI/_UI_Flow.md#built-without-a-doc).

## Dependencies

- [M_Quality](../Crafting/M_Quality.md): tiers.
- [M_Material_Processing](M_Material_Processing.md): the three stations that make components, and the imp that works them without timing.

## Used By

- [F02_Weapon_Crafting](../../01_Features/F02_Weapon_Crafting.md)

## Open Questions

- Should some of the other stations get a kind of hand work of their own later, e.g. the ratio at a Mixer or the right moment at a Stand?
- Should raw materials have their own quality that caps the result, or is quality purely a product of player skill?
