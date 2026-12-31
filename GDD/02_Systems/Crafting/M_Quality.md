---
id: M_Quality
type: mechanic
system: Crafting
status: Draft
---

# Weapon Stats & Quality Tiers

> **System:** [_Crafting_System](_Crafting_System.md) · **Technical:** [_Crafting_Module › Stats and Quality](../../../Technical_Design/Crafting/_Crafting_Module.md#stats-and-quality)

## Summary

Every weapon has exactly two stats, Quality and Base Damage. Quality comes from the hands that made its two components, Base Damage from what the payload is made of. Quality is grouped into named tiers.

**Contents:** [The Two Stats](#the-two-stats) · [Stocks](#stocks) · [Quality Tiers](#quality-tiers) · [What Is No Stat](#what-is-no-stat)

## The Two Stats

| Stat | Range | Where it comes from |
| --- | --- | --- |
| **Quality** | 1–100, a whole number | The average of both components' Quality; a half rounds up. A component gets its Quality as it is made ([M_Processing_Mini_Game](../Processing/M_Processing_Mini_Game.md)) |
| **Base Damage** | A constant of the payload's stock | The metal of the Blade or the essence of the Core |

- **Quality never changes after a component is made.** Neither the assembly nor a modifier touches it.
- **Neither Quality nor the foundation changes Base Damage.** Two swords of one metal hit equally hard, whoever made them.

## Stocks

A stock is the material a component is made of: a metal for a Blade, an essence for a Core, a timber for a Hilt or a shaft. A station takes any of them for the same component ([_Item_List › Components](../../03_Entities/Items/_Item_List.md#components)).

- **The stock is a property of the component,** not another item: a Blade of Star-steel and a Blade of iron are both Blades.
- **A stock sets one constant of the weapon and nothing else.** That of the payload sets Base Damage, that of the foundation how long the weapon's treatments last ([M_Weapon_Modifiers › Treatments](M_Weapon_Modifiers.md#treatments)).
- **A Turned Shaft has its stock already:** it remembers the timber it was turned from and hands it on to the Hilt or the shaft. Wherever a recipe asks for a Turned Shaft, one of any timber does.
- **A different substance makes a different thing.** A treated metal such as Quenched or Hexed Steel makes a modifier, never a component.

### Equal Units

Two components or two weapons are equal only when everything they are made of is equal: stock, Quality and modifiers. They still do not stack ([Inventory › Stack Sizes](../../06_Balancing/Inventory.md#stack-sizes)). Two Turned Shafts are equal when they are of one timber.

## Quality Tiers

Quality tiers are named bands of the one Quality stat: **Crude**, **Standard**, **Masterwork** and **Flawless**. They add no hidden bonus.

- **Standard** is what a skipped timing gives.
- **Crude** is a botched one, **Masterwork** a good one, and **Flawless** needs nearly every strike to be perfect.

## What Is No Stat

- **A stock** is an identity: the name and the look follow it ([M_Weapon_Naming](M_Weapon_Naming.md)).
- **A modifier** has a constant strength of its own that Quality does not change ([M_Weapon_Modifiers](M_Weapon_Modifiers.md)).

## Tunable Parameters

Values: [Crafting › Quality Tiers](../../06_Balancing/Crafting.md#quality-tiers), [Payload Damage](../../06_Balancing/Crafting.md#payload-damage), [Foundation Timber](../../06_Balancing/Crafting.md#foundation-timber)

## UI

- [UI_Backpack](../../05_UI/Screens/UI_Backpack.md), [UI_Assembly_Bench](../../05_UI/Screens/UI_Assembly_Bench.md): Quality with its tier, and Base Damage, in the details of the selected slot.

## Dependencies

- [M_Processing_Mini_Game](../Processing/M_Processing_Mini_Game.md): the timing that gives a component its Quality.
- [M_Assembly](M_Assembly.md): the two components of a weapon.

## Used By

- [F02_Weapon_Crafting](../../01_Features/F02_Weapon_Crafting.md)

## Waits for Later Steps

- **What a tier is good for:** which client takes a Crude weapon, asks for a Masterwork or pays more for a Flawless one: with Orders.
- **What Base Damage does:** with Combat.
- **The glow of a Flawless weapon:** with the art.
