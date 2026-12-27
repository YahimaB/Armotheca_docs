---
id: M_Magic_Orb
type: mechanic
system: Combat
status: Draft
---

# Magic Orb

> **System:** [_Combat_System](_Combat_System.md) · **Technical:** [_Combat_Module › Controller and Orb System](../../../Technical_Design/Combat/_Combat_Module.md#controller-and-orb-system)

## Summary

A wand or staff in a weapon slot fires a glowing orb by itself at the nearest enemy in range.

## Rules

1. **Trigger:** at its interval the weapon fires, if an enemy is within range ([M_Auto_Attack](M_Auto_Attack.md)).
2. **Projectile:** the orb flies straight at the nearest enemy.
3. **Hit:** the orb stops at the **first enemy or wall** it touches and deals Base Damage to that enemy only, changed by the weapon's modifiers ([M_Attack_Modifiers](M_Attack_Modifiers.md), [M_Element_Effects](M_Element_Effects.md)).
4. **No resource cost:** there is no mana at this stage; the interval is the only limiter.

## Tunable Parameters

Values: [Combat › Magic Orb](../../06_Balancing/Combat.md#magic-orb)

## Feedback

Orb colour from the core's element, small burst on impact, enemy flash.

## Dependencies

- [E_Wand](../../03_Entities/Items/Weapons/E_Wand/E_Wand.md), [E_Staff](../../03_Entities/Items/Weapons/E_Staff/E_Staff.md), [M_Auto_Attack](M_Auto_Attack.md)

## Used By

- [F04_Combat](../../01_Features/F04_Combat.md)
