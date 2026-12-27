---
id: M_Horde_Forecast
type: mechanic
system: Exploration
status: Draft
---

# Horde Forecast

> **System:** [_Exploration_System](_Exploration_System.md) · **Technical:** [_Exploration_Module](../../../Technical_Design/Exploration/_Exploration_Module.md)

## Summary

Every Magic Door shows what the horde behind it is hardened against and what it is weak to. The forecast turns from time to time, so the team keeps changing the treatments on its weapons.

## Rules

1. **A forecast names four things:** one On-hit Element and one On-hit Action the horde is **hardened** against, and one of each it is **weak** to ([M_Weapon_Modifiers](../Crafting/M_Weapon_Modifiers.md)).
2. **Hardened means less, weak means more.** A hit with a hardened Element or Action does less of that modifier's effect on the horde; a weak one does more.
3. **The door shows it before anyone goes in** ([E_Magic_Door](../../03_Entities/Props/Interactive/E_Magic_Door/E_Magic_Door.md)), so the team chooses weapons and treatments in the workshop.
4. **The forecast turns at the pace treatments fade:** about when a treatment is used up, the forecast of a realm has changed too.
5. **Each realm has its own forecast.**
6. **Only treatments are forecast.** Basic and Shape modifiers stay for good and are never hardened against.
7. **A player carries two weapons** ([M_Carry_Model](../Interaction/M_Carry_Model.md)), so one player cannot cover every forecast: the team spreads its treatments across its members.

## Tunable Parameters

Values are not set yet.

| Parameter | Meaning |
| --- | --- |
| Hardened | How much less a hardened Element or Action does |
| Weak | How much more a weak one does |
| Turn | How many expeditions a forecast holds |

## Edge Cases

- A forecast never names a modifier the team has not researched as the only weak one of its group.
- The forecast does not turn while an expedition is in the realm.

## UI

- The forecast on the door has no doc yet: [_UI_Flow › Screens](../../05_UI/_UI_Flow.md#screens).

## Dependencies

- [M_Weapon_Modifiers](../Crafting/M_Weapon_Modifiers.md): the treatments that are forecast, and how long they last.
- [M_Element_Effects](../Combat/M_Element_Effects.md), [M_Attack_Modifiers](../Combat/M_Attack_Modifiers.md): the effects that grow and shrink.
- [M_Door_Lifecycle](M_Door_Lifecycle.md): an expedition, the unit the forecast counts in.

## Used By

- [F03_Expeditions](../../01_Features/F03_Expeditions.md), [F04_Combat](../../01_Features/F04_Combat.md)

## Open Questions

- How much a hardened horde resists and how much a weak one suffers.
- Does the forecast cover Elemental Beasts and Apex Guardians, or the Minor Fauna only?
- Does a forecast turn by expeditions into its realm, by expeditions anywhere, or by time?
- Both edge cases are working assumptions.
- In Prestige, is the forecast one more Chaos Modifier ([M_Prestige](../Endgame/M_Prestige.md)) or apart from them?
