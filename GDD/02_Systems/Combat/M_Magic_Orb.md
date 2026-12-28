---
id: M_Magic_Orb
type: mechanic
system: Combat
status: Draft
---

# Magic Orb

> **System:** [_Combat_System](_Combat_System.md) · **Technical:** [_Combat_Module › Automatic Attacks](../../../Technical_Design/Combat/_Combat_Module.md#automatic-attacks)

## Summary

A wand or a staff in the weapon slot fires a glowing orb by itself at the nearest enemy in range. A wand's orb is fast and strikes one enemy; a staff's orb is slow and passes through a whole line.

## Rules

1. **Trigger:** at its interval the weapon fires, if an enemy is within range ([M_Auto_Attack](M_Auto_Attack.md)). An enemy behind a wall is passed over for the next nearest that can be reached, so no orb is wasted on a rock.
2. **Projectile:** the orb flies straight at where the nearest enemy stands. A wall ends every orb.
3. **Wand and staff differ in how the orb meets enemies:**

   | | Wand | Staff |
   | --- | --- | --- |
   | Orb | Small and fast | Large and slow |
   | Interval | Short | Long |
   | Meets an enemy | Stops at the first one | Passes through every enemy in its line, each once per pass |
   | Good against | One dangerous target, a beast, a guardian | A crowd that comes from one side |
   | Pierce ([M_Attack_Modifiers](M_Attack_Modifiers.md)) | Flies on through a few more enemies | Turns round at the end of its range and passes through again |

4. **Hit:** the orb deals Base Damage to each enemy it hits, changed by the weapon's modifiers and by what it meets ([M_Hit_Rules](M_Hit_Rules.md)).
5. **No resource cost:** there is no mana; the interval is the only limiter.

## Tunable Parameters

Values: [Combat › Magic Orb](../../06_Balancing/Combat.md#magic-orb)

## Feedback

Orb colour from the weapon's Element, and the colour of its essence without one; small burst on impact, enemy flash. A staff's orb hums and can be followed with the eye.

## Dependencies

- [E_Wand](../../03_Entities/Items/Weapons/E_Wand/E_Wand.md), [E_Staff](../../03_Entities/Items/Weapons/E_Staff/E_Staff.md), [M_Auto_Attack](M_Auto_Attack.md)

## Used By

- [F04_Combat](../../01_Features/F04_Combat.md)
