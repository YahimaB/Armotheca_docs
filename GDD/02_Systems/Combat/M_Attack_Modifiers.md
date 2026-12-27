---
id: M_Attack_Modifiers
type: mechanic
system: Combat
status: Draft
---

# Attack Modifiers

> **System:** [_Combat_System](_Combat_System.md) · **Technical:** [_Combat_Module › Attacks](../../../Technical_Design/Combat/_Combat_Module.md#attacks)

## Summary

A weapon's Basic, Shape and On-hit Action modifiers change its automatic attack: its numbers, its form and what a hit does next. The fourth group, On-hit Element, is in [M_Element_Effects](M_Element_Effects.md).

## Rules

1. A modifier acts on every automatic attack of the weapon that carries it ([M_Auto_Attack](M_Auto_Attack.md)). How a weapon gets a modifier and how long it keeps it: [M_Weapon_Modifiers](../Crafting/M_Weapon_Modifiers.md).
2. **Basic** changes the plain numbers. Each one is a trade, except Layered.

   | Modifier | Tier | What it does |
   | --- | --- | --- |
   | Heavy | I | More damage, slower attacks |
   | Swift | II | Faster attacks, less damage |
   | Keen | III | Passes armour; less damage |
   | Hard | IV | Critical hits; slower attacks |
   | Slayer | V | More damage to big enemies, less to small ones |
   | Layered | VIII | More damage and faster attacks |

3. **Shape** changes the form of the attack, for a sword's swing ([M_Sword_Swing](M_Sword_Swing.md)) and for an orb ([M_Magic_Orb](M_Magic_Orb.md)).

   | Modifier | Tier | Sword | Wand and staff |
   | --- | --- | --- | --- |
   | Long | I | Longer reach | Longer range |
   | ★ Forked | II | Two weaker swings side by side | Two weaker orbs side by side |
   | ★ Ring | IV | Swings full circle | The orb circles the player |
   | ★ Seeking | V | The swing turns to the next enemy | The orb homes in |
   | Focused | VI | Much longer reach, narrower | Much longer range, narrower |
   | Broad | VII | Wider swing | Bigger orb |

4. **On-hit Action** is what a hit does next.

   | Modifier | Tier | What it does |
   | --- | --- | --- |
   | ★ Pierce | I | The hit goes on through the enemies behind the target |
   | Impact | II | Pushes the target back |
   | ★ Burst | III | A small blast around the target damages the enemies beside it |
   | ★ Chain | VI | The hit jumps to enemies near the target |
   | ★ Echo | VII | Every hit lands a second, weaker time |
   | ★ Hunger | VIII | A kill heals the wielder a little |

5. **A modifier's strength is a constant of the modifier.** It is the same on every weapon that carries it; Quality and the weapon's materials do not change it. Where a modifier deals damage, that damage is a share of the hit's Base Damage ([M_Quality](../Crafting/M_Quality.md)).
6. **Modifiers of different groups work together.** A Forked, Burning, Piercing sword swings twice, and both swings burn and pierce.
7. **An Action acts once per hit.** A hit made by an Action (a Chain jump, a Burst, an Echo) does not start that Action again.
8. **Impact pushes Minor Fauna only**, like the push of a sword ([_Mob_Roster › Shared Rules](../../03_Entities/Mobs/_Mob_Roster.md#shared-rules)).
9. **The horde can be hardened against an Action or weak to it** ([M_Horde_Forecast](../Exploration/M_Horde_Forecast.md)).

## Tunable Parameters

Values are not set yet. Values of the cut Impact, Chain and Burst effects, as a starting point: [Combat › Element Effects](../../06_Balancing/Combat.md#element-effects).

| Parameter | Meaning |
| --- | --- |
| Damage and interval change | What Heavy, Swift, Keen, Hard, Slayer and Layered add and take |
| Reach, range and size change | What Long, Focused and Broad add and take |
| Share of Base Damage | What a Forked hit, a Burst, a Chain jump and an Echo deal |
| Targets | How many enemies a Pierce passes and a Chain jumps to |
| Heal | What a Hunger kill gives back |

## Feedback

Each Action has its own mark at the hit: a streak through the line for Pierce, a blast ring for Burst, an arc between targets for Chain, a ghost of the hit for Echo.

## Dependencies

- [M_Auto_Attack](M_Auto_Attack.md): the attacks a modifier changes.
- [M_Weapon_Modifiers](../Crafting/M_Weapon_Modifiers.md): what a weapon carries.
- [M_Quality](../Crafting/M_Quality.md): Base Damage.

## Used By

- [F04_Combat](../../01_Features/F04_Combat.md)

## Open Questions

- **Four modifiers need things combat does not have:** armour (Keen, and Sunder of [M_Element_Effects](M_Element_Effects.md)), critical hits (Hard) and a class of big enemies (Slayer). Each has to be designed before its modifier works ([_Mob_Roster › Gaps](../../03_Entities/Mobs/_Mob_Roster.md#gaps)).
- Which Actions and Shapes work on Apex Guardians: does a Seeking orb home in on one, does Hunger heal on a kill of its adds only?
- How Ring and Seeking read for a sword, whose swing already picks the nearest enemy.
- Does Echo repeat the Element's status and the other modifiers of the hit?
- Rule 7 is a working assumption, made so that Chain, Burst and Echo cannot feed each other without end.
