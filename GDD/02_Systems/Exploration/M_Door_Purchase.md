---
id: M_Door_Purchase
type: mechanic
system: Exploration
status: Draft
---

# Door Purchase

> **System:** [_Exploration_System](_Exploration_System.md) · **Technical:** [_Progression_Module › Technical Specifications](../../../Technical_Design/Progression/_Progression_Module.md#technical-specifications)

## Summary

A Magic Door goes on sale when its tier of the technology tree opens, and is unlocked when the team pays its gold price.

## Rules

1. Every door stands in the Threshold of Portals from the start. Once a door's **required tier** is open for research ([M_Research](../Progression/M_Research.md)), the door is for sale ([E_Magic_Door](../../03_Entities/Props/Interactive/E_Magic_Door/E_Magic_Door.md)).
2. The team **pays the door's gold price** from the shared treasury with a hold-to-confirm interaction on the plaque, to avoid accidental purchases.
3. The first door (Verdant Corruption) is owned at the start.
4. A door goes on sale with the tier that first needs its realm's raws, so a new door always comes with new stations to feed. The team can research first and buy the door later, or the other way round.
5. Commissions only request materials obtainable through doors the team owns ([_Orders_System](../Orders/_Orders_System.md)).

## Player Input

Hold interact on the price plaque ([M_Continuous_Interaction](../Interaction/M_Continuous_Interaction.md)).

## Tunable Parameters

Values: [Progression › Doors](../../06_Balancing/Progression.md#doors), [Exploration › Doors](../../06_Balancing/Exploration.md#doors)

## UI

- [UI_Interaction_Prompt](../../05_UI/Hud/UI_Interaction_Prompt.md): price plaque prompt.

## Dependencies

- [M_Research](../Progression/M_Research.md), [M_Currencies](../Progression/M_Currencies.md)

## Used By

- [F03_Expeditions](../../01_Features/F03_Expeditions.md), [F05_Shop_Progression](../../01_Features/F05_Shop_Progression.md)

## Open Questions

- Should door prices scale in Prestige mode, or should doors stay owned permanently across prestige runs?
