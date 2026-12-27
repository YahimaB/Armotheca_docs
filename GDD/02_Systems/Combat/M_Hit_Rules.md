---
id: M_Hit_Rules
type: mechanic
system: Combat
status: Draft
---

# Hit Rules (Damage, Armour, Critical Hits, Big Enemies)

> **System:** [_Combat_System](_Combat_System.md) · **Technical:** [_Combat_Module › Hit Resolution](../../../Technical_Design/Combat/_Combat_Module.md#hit-resolution)

## Summary

What a hit of a player's weapon does to an enemy, step by step. Armour, critical hits and size are plain rules with few numbers, so a modifier that touches one of them is felt at once.

## Rules

1. **A hit is worked out in this order:**

   | Step | What happens |
   | --- | --- |
   | 1. Damage | The weapon's Base Damage ([M_Quality](../Crafting/M_Quality.md)), times what its Basic and Shape modifiers make of it ([M_Attack_Modifiers](M_Attack_Modifiers.md)) |
   | 2. Size | Slayer: more against a big enemy, less against any other |
   | 3. Critical hit | Hard: a chance that the hit counts double |
   | 4. Curse | Hex on the target: more |
   | 5. Armour | The target's armour is taken off, unless the weapon is Keen |
   | 6. Floor | A hit always does at least a small share of what it had before armour |

   Then the hit leaves its Element's status ([M_Element_Effects](M_Element_Effects.md)) and starts its Action.
2. **Armour is a flat amount** taken off every single hit. Many light hits suffer more from it than a few heavy ones: that is what sets Heavy and Swift apart.
3. **Only some enemies are armoured** ([Combat › Mobs](../../06_Balancing/Combat.md#mobs)): the brutes heavily, Elemental Beasts lightly, Apex Guardians more with every realm. The rest of the horde has none.
4. **Sunder can push armour below zero.** Every hit on such a target does that much more, so Sunder is worth something against an unarmoured horde as well.
5. **Without Hard there are no critical hits.** No weapon has a hidden chance.
6. **Big enemies** are Elemental Beasts, Apex Guardians and the armoured brutes. Everything else counts as small. Big enemies are never pushed or staggered.
7. **A second hit is a hit too.** What Pierce, Burst, Chain and Echo do to further targets runs through the same steps with a share of the damage, leaves the Element's status, and shares the luck of the first hit: if that was critical, all of them are. It starts no Action of its own.
8. **Damage over time** (Burn) ignores armour, size and critical hits.
9. **Mobs hit players by simpler rules:** the damage of their data, less while they carry Quell. Players have no armour.

## Tunable Parameters

Values: [Combat › Hit Rules](../../06_Balancing/Combat.md#hit-rules)

## Feedback

A critical hit flashes white and sounds heavier. A hit that armour has mostly eaten gives a dull clang and a grey spark, so a player learns within seconds that this weapon does not fit this enemy.

## Dependencies

- [M_Quality](../Crafting/M_Quality.md): Base Damage.
- [_Mob_Roster](../../03_Entities/Mobs/_Mob_Roster.md): armour and size of each mob.

## Used By

- [F04_Combat](../../01_Features/F04_Combat.md)
