---
id: M_Magic_Orb
type: mechanic
system: Combat
status: Draft
---

# Magic Orb

> **System:** [_Combat_System](_Combat_System.md) · **Technical:** [_Combat_Module › Controller and Orb System](../../../Technical_Design/Combat/_Combat_Module.md#controller-and-orb-system)

## Summary

Wands and staves fire a glowing orb that hits the first enemy in its path.

## Rules

1. **Projectile:** the orb fires straight in the facing direction, with light aim assist toward the nearest enemy in a narrow cone.
2. **Hit:** the orb stops at the **first enemy or wall** it touches and deals Base Damage to that enemy only.
3. **Mobility:** the player can walk (not sprint) while casting. Other states: [_Movement_System › Interactions](../Movement/_Movement_System.md#interactions).
4. **No resource cost:** there is no mana at this stage; the cooldown is the only limiter.
5. Holding the button repeats the cast at the cooldown rate.

## Player Input

Attack button with a wand or staff in the hands, or with empty hands, which draws one ([M_Carry_Model](../Interaction/M_Carry_Model.md)); hold to repeat.

## Tunable Parameters

Values: [Combat › Magic Orb](../../06_Balancing/Combat.md#magic-orb)

## Feedback

Orb colour from the core's element, small burst on impact, enemy flash.

## Dependencies

- [E_Wand](../../03_Entities/Items/Weapons/E_Wand/E_Wand.md), [E_Staff](../../03_Entities/Items/Weapons/E_Staff/E_Staff.md)

## Used By

- [F04_Combat](../../01_Features/F04_Combat.md)
