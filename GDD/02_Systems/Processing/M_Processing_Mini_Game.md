---
id: M_Processing_Mini_Game
type: mechanic
system: Processing
status: Draft
---

# Processing Mini-Games

> **System:** [_Processing_System](_Processing_System.md) · **Technical:** [_Processing_Module › Architecture](../../../Technical_Design/Processing/_Processing_Module.md#architecture--implementation-approaches)

## Summary

Optional, lightweight timing interactions at stations that set a component's Quality.

## Rules

1. Mini-games are **rhythmic micro-interactions**, not full-screen pausing puzzles.
2. **Strikes and cuts** (Rune Anvil, Carving Spindle): a sweeping cursor crosses a target zone for a series of strikes or cuts. Each one is Perfect, Good or Off-beat and adjusts Quality from a base value.
3. **Heat regulation** (Essence Alembic): the player keeps the temperature inside the sweet-spot zone with flame valves for a set time.
4. **Accessibility guarantee:** a player who skips the timing (or has accessibility aids enabled) still completes the station and receives a baseline **Standard** component.
5. Engaging with the mini-game lets players reach **Masterwork** and **Flawless**, which top-paying Collector and Academy commissions require.
6. **Forgiving failure:** botched mini-games never destroy materials; they yield Crude or Standard items.
7. Final Quality is always clamped to **1–100**.
8. **Only hands play the timing.** A station worked by a Bound Tool gives the baseline of rule 4 ([M_Resource_Processing › Hands and Helpers](M_Resource_Processing.md#hands-and-helpers)).

## Player Input

Timed presses during the station's continuous interaction.

## Tunable Parameters

Values: [Processing › Anvil Strike](../../06_Balancing/Processing.md#anvil-strike), [Processing › Carving](../../06_Balancing/Processing.md#carving), [Processing › Heat Regulation](../../06_Balancing/Processing.md#heat-regulation), [Processing › Accessibility](../../06_Balancing/Processing.md#accessibility)

## UI

- Timing bar and gauge: [_UI_Flow › Built Without a Doc](../../05_UI/_UI_Flow.md#built-without-a-doc).

## Dependencies

- [M_Quality](../Crafting/M_Quality.md): tiers.

## Used By

- [F02_Weapon_Crafting](../../01_Features/F02_Weapon_Crafting.md)

## Open Questions

- A Core gets its Quality where it is made, at the Spirit Stand, which has no timing yet; heat regulation sits at the Essence Alembic, which makes no component.
- The three timings are carried over from the cut Anvil, Carving Bench and Purity Distiller to the stations that took their jobs. Which of the other stations of the technology tree gets a timing, and which a new kind of hand work, e.g. the ratio at a Mixer or the right moment at a Stand?
- Should raw materials have their own quality that caps the result, or is quality purely a product of player skill?
