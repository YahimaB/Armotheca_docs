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

## Rules

1. Mini-games are **rhythmic micro-interactions**, not full-screen pausing puzzles.
2. **Only the making of a component has a timing,** because only components have Quality. Every other job is a plain hold or runs alone, and working a modifier into a component is a plain hold that leaves its Quality as it is.
3. **Strikes and cuts** (a Blade at the Rune Anvil; a Hilt or a shaft at the Carving Spindle): a sweeping cursor crosses a target zone for a series of strikes or cuts. Each one is Perfect, Good or Off-beat and adjusts Quality from a base value.
4. **Holding the spirit** (a Core at the Spirit Stand): the essence struggles in its cage of wire. Holding the button tightens the cage, letting go loosens it, and the player keeps it inside the sweet-spot zone for a set time. It is the heat regulation of the cut Purity Distiller with another picture.
5. **Accessibility guarantee:** a player who skips the timing (or has accessibility aids enabled) still completes the station and receives a baseline **Standard** component.
6. Engaging with the mini-game lets players reach **Masterwork** and **Flawless**, which top-paying Collector and Academy commissions require.
7. **Forgiving failure:** botched mini-games never destroy materials; they yield Crude or Standard items.
8. Final Quality is always clamped to **1–100**.
9. **Only hands play the timing.** A station worked by a Bound Tool gives the baseline of rule 5 ([M_Resource_Processing › Hands and Helpers](M_Resource_Processing.md#hands-and-helpers)).

## Player Input

Timed presses during the station's continuous interaction.

## Tunable Parameters

Values: [Processing › Anvil Strike](../../06_Balancing/Processing.md#anvil-strike), [Processing › Carving](../../06_Balancing/Processing.md#carving), [Processing › Holding the Spirit](../../06_Balancing/Processing.md#holding-the-spirit), [Processing › Accessibility](../../06_Balancing/Processing.md#accessibility)

## UI

- Timing bar and gauge: [_UI_Flow › Built Without a Doc](../../05_UI/_UI_Flow.md#built-without-a-doc).

## Dependencies

- [M_Quality](../Crafting/M_Quality.md): tiers.

## Used By

- [F02_Weapon_Crafting](../../01_Features/F02_Weapon_Crafting.md)

## Open Questions

- Should some of the other stations get a kind of hand work of their own later, e.g. the ratio at a Mixer or the right moment at a Stand?
- Should raw materials have their own quality that caps the result, or is quality purely a product of player skill?
