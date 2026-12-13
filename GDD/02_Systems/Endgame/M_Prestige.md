---
id: M_Prestige
type: mechanic
system: Endgame
status: Draft
---

# Prestige Endless Mode

> **System:** [_Endgame_System](_Endgame_System.md) · **Technical:** [_Endgame_Module](../../../Technical_Design/Endgame/_Endgame_Module.md)

## Summary

After the campaign, the team keeps playing in a harder and richer world, and can forge the Uber-Weapon again.

## Rules

1. Every completed ritual raises the team's **Prestige rank** by one and uses up the four catalysts ([M_Forging_Ritual](M_Forging_Ritual.md)).
2. The Apex Guardians return, so their catalysts can be won again.
3. Each rank raises the health and damage of mobs and guardians, and the gold of new letters.
4. Every door opening brings one **chaos modifier**:
   - **Swarming:** mobs arrive faster.
   - **Frenzied:** mobs move faster.
   - **Bountiful:** rare node variants appear more often.
5. The Celestial Court starts sending letters ([E_Celestial_Court](../../03_Entities/NPCs/Clients/E_Celestial_Court/E_Celestial_Court.md)).

## Tunable Parameters

Values: [Endgame › Prestige Endless Mode](../../06_Balancing/Endgame.md#prestige-endless-mode)

## UI

- Prestige rank on the victory screen: [_UI_Flow › Built Without a Doc](../../05_UI/_UI_Flow.md#built-without-a-doc).

## Dependencies

- [M_Realm_Instancing](../Exploration/M_Realm_Instancing.md), [M_Mob_Spawning](../Exploration/M_Mob_Spawning.md), [M_Node_Spawning](../Exploration/M_Node_Spawning.md): what the modifiers change.

## Used By

- [F06_Uber_Weapon](../../01_Features/F06_Uber_Weapon.md)

## Open Questions

- Does everything except the catalysts carry over, as in the build (gold, tiers, doors and stock)?
