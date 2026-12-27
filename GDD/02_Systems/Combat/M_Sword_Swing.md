---
id: M_Sword_Swing
type: mechanic
system: Combat
status: Draft
---

# Sword Swing

> **System:** [_Combat_System](_Combat_System.md) · **Technical:** [_Combat_Module › Automatic Attacks](../../../Technical_Design/Combat/_Combat_Module.md#automatic-attacks)

## Summary

A sword in a weapon slot swings by itself in an arc at the nearest enemy within reach.

## Rules

1. **Trigger:** at its interval the sword swings, if an enemy is within reach ([M_Auto_Attack](M_Auto_Attack.md)). The arc is centred on the nearest enemy, wherever the player faces.
2. **Hit area:** an arc. One swing can hit **several enemies**, but each enemy at most once per swing.
3. **Damage:** Base Damage of the sword per hit, changed by the weapon's modifiers ([M_Attack_Modifiers](M_Attack_Modifiers.md), [M_Element_Effects](M_Element_Effects.md)).
4. **Knockback:** light; pushes and staggers only what is not big ([M_Hit_Rules](M_Hit_Rules.md)). It does not interrupt the step of a horde mob for long enough to hold a crowd.

## Tunable Parameters

Values: [Combat › Sword Swing](../../06_Balancing/Combat.md#sword-swing)

## Feedback

Swings alternate right-to-left and left-to-right. Short hit-stop, enemy flash, impact sound tied to blade material.

## Dependencies

- [E_Sword](../../03_Entities/Items/Weapons/E_Sword/E_Sword.md), [M_Auto_Attack](M_Auto_Attack.md)

## Used By

- [F04_Combat](../../01_Features/F04_Combat.md)

## Open Questions

- Should the arc follow the player's facing instead of the nearest enemy, so that turning the character matters?
