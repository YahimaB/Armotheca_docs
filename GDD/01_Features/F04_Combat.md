---
id: F04_Combat
type: feature
status: Draft
priority: Must
owner:
milestone: Phase 1
pillars: [Dimensional Contract Cycle]
---

# Combat

> **Hub:** [_Feature_List](_Feature_List.md) · **Technical:** [_Module_Map › Features](../../Technical_Design/_Module_Map.md#features)

## Purpose

Combat is a means to an end: it keeps the team alive while they harvest and it produces the essence cores that wands and staves are made from. In a realm a horde closes in from every side and the weapons in a player's slots attack by themselves, so fighting is a matter of where to stand, when to roll and which weapons to bring ([_Combat_System](../02_Systems/Combat/_Combat_System.md)). It never competes with the shop for attention: there are no attacks to learn, no levels to gain and no hidden numbers: everything a weapon does beyond its Base Damage comes from the modifiers the team put on it ([M_Weapon_Modifiers](../02_Systems/Crafting/M_Weapon_Modifiers.md)). The only way to get stronger is to forge better weapons, which is the shop's work. The horde is what makes staying longer in a realm a gamble ([_Mob_Roster](../03_Entities/Mobs/_Mob_Roster.md)).

## Player Experience

- **The workshop is the build:** the two weapons a player carries and the modifiers on them decide how they fight, and all of it was made at the team's own stations.
- **Pick up and fight:** a workshop player can put any sword or wand into a slot, run through a door and contribute immediately.
- **Clear roles without classes:** swords clear what comes close; wands and staves thin the horde before it arrives.
- **Modifiers that are felt:** a Burning blade leaves a trail of burning mobs, a Chilling orb slows the wave, a Chain rune jumps through the crowd.
- **A team that covers the spread:** with two weapons each, no player answers every forecast alone, so the team decides who carries which treatment.
- **Protect the gatherers:** a player locked into harvesting cannot dodge, making bodyguarding a real role.
- **Readable danger:** the horde hurts by touch, so the danger is being surrounded; beasts and guardians telegraph every attack so that the roll is the answer, not a guess.
- **Hunt with purpose:** players seek out specific mobs because a letter needs their essence core.
- **Crafting pride:** players win with weapons they forged themselves.

## References

- **Vampire Survivors:** weapons that attack by themselves while the player only moves; a horde that grows until it overwhelms.
- **Deep Rock Galactic: Survivor:** automatic weapons in service of a gathering objective.
- **Moonlighter:** roll as defence; readable enemies dropping themed materials.
- **Hades:** crisp hit feedback (hit-stop, flash, knockback); short dash with brief invulnerability.
- **Deep Rock Galactic:** combat as protection for a gathering objective, with hold-to-revive; escalating swarms.
- **Enter the Gungeon:** readable, slow projectiles avoided by rolling.
- **Monster Hunter:** monster parts defining crafted weapon identity.

## Mechanics

- [M_Auto_Attack](../02_Systems/Combat/M_Auto_Attack.md), [M_Sword_Swing](../02_Systems/Combat/M_Sword_Swing.md), [M_Magic_Orb](../02_Systems/Combat/M_Magic_Orb.md), [M_Attack_Modifiers](../02_Systems/Combat/M_Attack_Modifiers.md), [M_Element_Effects](../02_Systems/Combat/M_Element_Effects.md), [M_Hit_Rules](../02_Systems/Combat/M_Hit_Rules.md), [M_Health_And_Downed](../02_Systems/Combat/M_Health_And_Downed.md)
- [M_Roll](../02_Systems/Movement/M_Roll.md): the main defensive tool.
- [M_Quality](../02_Systems/Crafting/M_Quality.md): Base Damage. [M_Weapon_Modifiers](../02_Systems/Crafting/M_Weapon_Modifiers.md): what a weapon carries and how long.
- [M_Horde_Forecast](../02_Systems/Exploration/M_Horde_Forecast.md): what the horde is hardened against and weak to.
- [M_Inventory_Player](../02_Systems/Inventory/M_Inventory_Player.md): the two weapon slots.
- [M_Mob_Spawning](../02_Systems/Exploration/M_Mob_Spawning.md), [M_Realm_Pressure](../02_Systems/Exploration/M_Realm_Pressure.md), [M_Realm_Camera](../02_Systems/Exploration/M_Realm_Camera.md)

## Entities

- [E_Player](../03_Entities/Player/E_Player/E_Player.md)
- [E_Sword](../03_Entities/Items/Weapons/E_Sword/E_Sword.md), [E_Wand](../03_Entities/Items/Weapons/E_Wand/E_Wand.md), [E_Staff](../03_Entities/Items/Weapons/E_Staff/E_Staff.md)
- [_Mob_Roster](../03_Entities/Mobs/_Mob_Roster.md)

## Locations

- Realms only; no combat in [L00_Workshop](../04_Locations/L00_Workshop/L00_Workshop.md). See [_World_Map](../04_Locations/_World_Map.md).

## UI

- [UI_Weapon_Slots](../05_UI/Hud/UI_Weapon_Slots.md): which weapons attack and when. [UI_Weapon_Modifiers](../05_UI/Widgets/UI_Weapon_Modifiers.md): what they carry.
- Player health and the downed / bleed-out display: [_UI_Flow › Built Without a Doc](../05_UI/_UI_Flow.md#built-without-a-doc).

## Scope

| Item | MVP | Stretch |
| --- | --- | --- |
| Automatic sword swings and magic orbs, health and downed state | Yes | |
| Weapon modifiers and the horde forecast | Yes | |
| Apex Guardian encounters | Yes | |
| Quality effects in combat | | After a deliberate revision of the stat lock |
| Levelling inside an expedition | | Not planned: forged weapons are the only growth |

Which phase delivers what: [Development Roadmap](../../Development_Phases/Development_Roadmap.md).
