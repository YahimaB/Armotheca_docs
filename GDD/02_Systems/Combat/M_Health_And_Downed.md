---
id: M_Health_And_Downed
type: mechanic
system: Combat
status: Draft
---

# Health, Downed & Revive

> **System:** [_Combat_System](_Combat_System.md) · **Technical:** [_Combat_Module › Player Downed Flow](../../../Technical_Design/Combat/_Combat_Module.md#player-downed-flow-host)

## Summary

Players have a health pool; at zero they are downed and can be revived until they bleed out.

## Rules

1. Players have a health pool. Mobs deal fixed damage, by touch or by attack, defined in mob data ([_Mob_Roster](../../03_Entities/Mobs/_Mob_Roster.md)).
2. **Invulnerability:** players are invulnerable during the first part of a roll ([M_Roll](../Movement/M_Roll.md)) and briefly after taking a hit.
3. **Downed:** at 0 health a player becomes *Downed*: they cannot act and a bleed-out timer starts.
4. **Revive:** a teammate revives them with a continuous interaction ([M_Continuous_Interaction](../Interaction/M_Continuous_Interaction.md)); revived players return with part of their health. The reviver's weapons keep attacking meanwhile ([M_Auto_Attack](M_Auto_Attack.md)).
5. **Bleed-out:** if the timer runs out, the player is **ejected to the workshop**. The backpack's contents are dropped in the realm; the weapon slots are kept. When nobody inside the realm can stand, so nobody can help, the timer is cut short.
6. As an expedition member, an ejected player can re-enter to recover the cargo while a teammate is still inside; if nobody is left, the realm and its dropped cargo are gone ([M_Door_Lifecycle](../Exploration/M_Door_Lifecycle.md)).
7. Health regenerates fully on returning through a door.

## Tunable Parameters

Values: [Combat › Health and Downed](../../06_Balancing/Combat.md#health-and-downed)

## UI

- Health and downed display: [_UI_Flow › Built Without a Doc](../../05_UI/_UI_Flow.md#built-without-a-doc).

## Dependencies

- [M_Inventory_Player › Losing Items](../Inventory/M_Inventory_Player.md#losing-items): dropped cargo.

## Used By

- [F04_Combat](../../01_Features/F04_Combat.md), [F07_Co_Op](../../01_Features/F07_Co_Op.md)
