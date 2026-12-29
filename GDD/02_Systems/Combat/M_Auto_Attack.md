---
id: M_Auto_Attack
type: mechanic
system: Combat
status: Draft
---

# Automatic Attacks

> **System:** [_Combat_System](_Combat_System.md) · **Technical:** [_Combat_Module › Automatic Attacks](../../../Technical_Design/Combat/_Combat_Module.md#automatic-attacks)

## Summary

In a realm every weapon in a player's weapon slots attacks by itself. The player moves, rolls and chooses where to stand; the weapons the team forged are the build.

## Rules

1. **Realms only.** No weapon attacks in the workshop ([_Combat_System › Interactions](_Combat_System.md#interactions)).
2. **No attack button.** Each weapon in a weapon slot ([M_Inventory_Player](../Inventory/M_Inventory_Player.md)) attacks on its own interval, in the way of its family: swords by [M_Sword_Swing](M_Sword_Swing.md), wands and staves by [M_Magic_Orb](M_Magic_Orb.md).
3. **Up to two weapons at once**, one per slot: a sword and a wand or staff. Two and no more: a player cannot bring a weapon for every enemy, so the team has to choose and to cover the spread between its players ([M_Horde_Forecast](../Exploration/M_Horde_Forecast.md)).
4. **A weapon needs a target.** It attacks the nearest enemy within its reach or range; with none there it waits and attacks as soon as one comes close.
5. **Only the slots attack.** Only a weapon in a slot is ready to fight; a weapon in the backpack is cargo and does nothing.
6. **Attacks go on in every player state except Downed:** walking, sprinting, jumping, rolling, and during a continuous interaction such as harvesting or reviving ([M_Continuous_Interaction](../Interaction/M_Continuous_Interaction.md)).
7. **Attacks never slow the player.**
8. **Damage** per hit is the weapon's Base Damage ([M_Quality](../Crafting/M_Quality.md)), changed by the modifiers the weapon carries ([M_Attack_Modifiers](M_Attack_Modifiers.md), [M_Element_Effects](M_Element_Effects.md)) and by what it meets ([M_Hit_Rules](M_Hit_Rules.md)). Quality has no effect.

## Player Input

None. A player chooses what attacks by filling the weapon slots before and during an expedition ([M_Inventory_Player](../Inventory/M_Inventory_Player.md)).

## Tunable Parameters

Values: [Combat › Sword Swing](../../06_Balancing/Combat.md#sword-swing), [Combat › Magic Orb](../../06_Balancing/Combat.md#magic-orb)

## Edge Cases

- A weapon taken out of its slot stops attacking at once; a weapon put into a slot inside a realm first attacks after one interval.
- A player who leaves the realm stops attacking the moment they pass the door or the Exit Portal.
- A downed player's weapons stay silent until the revive.

## Feedback

A weapon is seen for the moment of its attack, so teammates can tell which weapons a player brought.

## UI

- [UI_Weapon_Slots](../../05_UI/Hud/UI_Weapon_Slots.md): each filled slot shows the time to its next attack.

## Dependencies

- [M_Inventory_Player](../Inventory/M_Inventory_Player.md): the two weapon slots.
- [M_Sword_Swing](M_Sword_Swing.md), [M_Magic_Orb](M_Magic_Orb.md): what an attack is.
- [M_Attack_Modifiers](M_Attack_Modifiers.md), [M_Element_Effects](M_Element_Effects.md): what the weapon's modifiers change.

## Used By

- [F04_Combat](../../01_Features/F04_Combat.md)

## Open Questions

- Does the player need one action of their own on the old attack button, e.g. a short burst on a long cooldown?
