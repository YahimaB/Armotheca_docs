---
id: M_Attack_Modifiers
type: mechanic
system: Combat
status: Draft
---

# Attack Modifiers

> **System:** [_Combat_System](_Combat_System.md) · **Technical:** [_Combat_Module › Modifier Pipeline](../../../Technical_Design/Combat/_Combat_Module.md#modifier-pipeline)

## Summary

A weapon's Basic, Shape and On-hit Action modifiers change its automatic attack: its numbers, its form and what a hit does next. The fourth group, On-hit Element, is in [M_Element_Effects](M_Element_Effects.md).

## Rules

1. A modifier acts on every automatic attack of the weapon that carries it ([M_Auto_Attack](M_Auto_Attack.md)). How a weapon gets a modifier and how long it keeps it: [M_Weapon_Modifiers](../Crafting/M_Weapon_Modifiers.md).
2. **Basic** changes the plain numbers. Each one is a trade, except Layered.

   | Modifier | Tier | What it does |
   | --- | --- | --- |
   | Heavy | I | More damage, slower attacks |
   | Swift | II | Faster attacks, less damage |
   | Keen | III | Ignores armour; less damage |
   | Hard | IV | A chance of a double hit; slower attacks |
   | Slayer | V | More damage to big enemies, less to small ones |
   | Layered | VIII | More damage and faster attacks |

3. **Shape** changes the form of the attack, for a sword's swing ([M_Sword_Swing](M_Sword_Swing.md)) and for an orb ([M_Magic_Orb](M_Magic_Orb.md)).

   | Modifier | Tier | Sword | Wand and staff |
   | --- | --- | --- | --- |
   | Long | I | Longer reach | Longer range |
   | ★ Forked | II | Two weaker swings side by side | Two weaker orbs side by side |
   | ★ Ring | IV | Swings full circle, whoever stands where | The orb circles the player for a while instead of flying off. A wand's orb still bursts on the first enemy it meets, so several circle like a shield; a staff's orb grinds through all of them |
   | ★ Seeking | V | When the arc is done, the swing turns to the nearest enemy it has not hit and strikes once more, weaker | The orb homes in on the nearest enemy ahead of it |
   | Focused | VI | Much longer reach, narrower | Much longer range, narrower |
   | Broad | VII | Wider swing | Bigger orb |

4. **On-hit Action** is what a hit does next.

   | Modifier | Tier | What it does |
   | --- | --- | --- |
   | ★ Pierce | I | The hit goes on. A sword strikes a line of enemies behind its target, a wand's orb flies on through the next few, and a staff's orb, which passes through everything anyway, turns round at the end of its range and passes through again |
   | Impact | II | Pushes the target far back and staggers it |
   | ★ Burst | III | A small blast around the target damages the enemies beside it |
   | ★ Chain | VI | The hit jumps to enemies near the target |
   | ★ Echo | VII | Every hit lands a second, weaker time |
   | ★ Hunger | VIII | A kill heals the wielder a little |

5. **A modifier's strength is a constant of the modifier.** It is the same on every weapon that carries it; Quality and the weapon's materials do not change it. Where a modifier deals damage, that damage is a share of the hit that caused it ([M_Hit_Rules](M_Hit_Rules.md)).
6. **Modifiers of different groups work together.** A Forked, Burning, Piercing sword swings twice, and both swings burn and pierce.
7. **An Action acts once per hit.** A hit made by an Action (a Chain jump, a Burst, an Echo) starts no Action again, but it leaves the Element's status. So Burst and Chain spread a Burn through the crowd, and Echo renews it.
8. **Impact pushes only what is not big** ([M_Hit_Rules](M_Hit_Rules.md)), like the push of a sword.
9. **Everything else works on Apex Guardians too:** a Seeking orb homes in on one, and Hunger heals on every kill, its helpers' and its own.
10. **Hunger has a limit per second,** so a wielder in the thick of a horde heals steadily and not all at once.
11. **The horde can be hardened against an Action or weak to it** ([M_Horde_Forecast](../Exploration/M_Horde_Forecast.md)).

## Tunable Parameters

Values: [Combat › Weapon Modifiers](../../06_Balancing/Combat.md#weapon-modifiers)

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
- [M_Hit_Rules](M_Hit_Rules.md): armour, critical hits and size, which Keen, Hard and Slayer change.

## Used By

- [F04_Combat](../../01_Features/F04_Combat.md)
