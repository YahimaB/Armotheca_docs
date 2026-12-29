---
id: M_Horde_Forecast
type: mechanic
system: Exploration
status: Draft
---

# Horde Forecast

> **System:** [_Exploration_System](_Exploration_System.md) · **Technical:** [Horde › Forecast](../../../Technical_Design/Exploration/Horde.md#forecast)

## Summary

Every Magic Door shows what the horde behind it is hardened against and what it is weak to. The forecast turns from time to time, so the team keeps changing the treatments on its weapons.

## Rules

1. **A forecast names four things:** one On-hit Element and one On-hit Action the horde is **hardened** against, and one of each it is **weak** to ([M_Weapon_Modifiers](../Crafting/M_Weapon_Modifiers.md)).
2. **Hardened means half the strength, weak half as much again.** What the strength of each modifier is: [Combat › Weapon Modifiers](../../06_Balancing/Combat.md#weapon-modifiers). A hardened Burn burns half as hot, a weak Chain jumps with more damage. The hit itself is never changed: a weapon is always worth its Base Damage.
3. **It covers the horde and its beasts**, Minor Fauna and Elemental Beasts alike. Apex Guardians stand outside it.
4. **The door shows it before anyone goes in** ([E_Magic_Door](../../03_Entities/Props/Interactive/E_Magic_Door/E_Magic_Door.md)), so the team chooses weapons and treatments in the workshop.
5. **Each realm has its own forecast, and only its own expeditions turn it.** It turns after a set number of expeditions into that realm, once the last of them has ended, never while somebody is inside. The door also shows how many expeditions the forecast still holds, so a team can wait for a turn, or force one with a quick supply run.
6. **It turns at the pace treatments fade:** a treatment on the second timber is used up at about the time the forecast has changed.
7. **A new forecast is never the old one:** neither of its two weak treatments was weak before.
8. **Only treatments are forecast.** Basic and Shape modifiers stay for good and are never hardened against.
9. **A player carries two weapons** ([M_Inventory_Player](../Inventory/M_Inventory_Player.md)), so one player cannot cover every forecast: the team spreads its treatments across its members.
10. **In Prestige** the forecast stays as it is, beside the chaos modifier ([M_Prestige](../Endgame/M_Prestige.md)).

## Tunable Parameters

Values: [Exploration › Horde Forecast](../../06_Balancing/Exploration.md#horde-forecast)

| Parameter | Meaning |
| --- | --- |
| Hardened | How much less a hardened Element or Action does |
| Weak | How much more a weak one does |
| Turn | How many expeditions a forecast holds |

## Edge Cases

- What the horde is weak to is always a treatment the team has researched, as long as it has researched one of that group. What it is hardened against may be any other of the group.
- An expedition nobody entered does not count.
- A treatment researched after the forecast was rolled changes nothing until the next turn.

## UI

- [UI_Door_Forecast](../../05_UI/World/UI_Door_Forecast.md)

## Dependencies

- [M_Weapon_Modifiers](../Crafting/M_Weapon_Modifiers.md): the treatments that are forecast, and how long they last.
- [M_Element_Effects](../Combat/M_Element_Effects.md), [M_Attack_Modifiers](../Combat/M_Attack_Modifiers.md): the effects that grow and shrink.
- [M_Door_Lifecycle](M_Door_Lifecycle.md): an expedition, the unit the forecast counts in.

## Used By

- [F03_Expeditions](../../01_Features/F03_Expeditions.md), [F04_Combat](../../01_Features/F04_Combat.md)
