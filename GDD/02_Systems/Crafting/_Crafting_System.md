---
id: _Crafting_System
type: system
status: Draft
---

# Crafting System

> **Glossary:** [System](../../00_Overview/Glossary.md) · **Balancing:** [Crafting](../../06_Balancing/Crafting.md) · **Technical:** [_Crafting_Module](../../../Technical_Design/Crafting/_Crafting_Module.md)

## Overview

Turns two components into a finished weapon with exactly two stats, and gives it up to four modifiers. The stats stay deliberately simple: **Quality and Base Damage only** ([Vision › Locked Constraints](../../00_Overview/Vision.md#locked-constraints)); what a weapon does in a fight comes from its modifiers. Purpose and experience goals are in [F02_Weapon_Crafting](../../01_Features/F02_Weapon_Crafting.md).

## Mechanics

| ID | Summary | Status |
| --- | --- | --- |
| [M_Quality](M_Quality.md) | The two stats, the stock a component is made of, and the tiers of Quality | Draft |
| [M_Assembly](M_Assembly.md) | Two components become a weapon at the bench | Draft |
| [M_Weapon_Naming](M_Weapon_Naming.md) | Names that follow from what a weapon is made of | Draft |
| [M_Weapon_Modifiers](M_Weapon_Modifiers.md) | Four groups of modifiers made from materials; two of them fade | Draft |

How a component is made at a station belongs to [_Processing_System](../Processing/_Processing_System.md): the recipe to [M_Material_Processing › Components](../Processing/M_Material_Processing.md#components), the timing that sets its Quality to [M_Processing_Mini_Game](../Processing/M_Processing_Mini_Game.md).

### Look It Up

| Question | Where |
| --- | --- |
| What is a component made from, and where? | [_Item_List › Components](../../03_Entities/Items/_Item_List.md#components) |
| What does a metal, an essence or a timber give a weapon? | [Crafting › Payload Damage](../../06_Balancing/Crafting.md#payload-damage), [Foundation Timber](../../06_Balancing/Crafting.md#foundation-timber) |
| Which material gives which modifier? | [M_Weapon_Modifiers › The Modifiers](M_Weapon_Modifiers.md#the-modifiers) |

## Interactions

A component comes off its station with its stock and its Quality. [M_Assembly](M_Assembly.md) says which two make a weapon, [M_Quality](M_Quality.md) what the weapon's stats are, and [M_Weapon_Naming](M_Weapon_Naming.md) names it. [M_Weapon_Modifiers](M_Weapon_Modifiers.md) says what a component and a weapon carry. A finished weapon is an item like any other until a player puts it into a weapon slot ([M_Inventory_Player › Weapon Slots](../Inventory/M_Inventory_Player.md#weapon-slots)) or sends it to a client ([M_Letter_Flow](../Orders/M_Letter_Flow.md#sending-a-weapon)).

## Shared State

- **Stock and Quality of a component** (set at its station, owned by [M_Quality](M_Quality.md)), read by the assembly.
- **The modifiers of a component and of a weapon** (owned by [M_Weapon_Modifiers](M_Weapon_Modifiers.md)), read by the assembly and by the name.

## UI

- [UI_Assembly_Bench](../../05_UI/Screens/UI_Assembly_Bench.md), [UI_Weapon_Modifiers](../../05_UI/Widgets/UI_Weapon_Modifiers.md), [UI_Timing_Bar](../../05_UI/Hud/UI_Timing_Bar.md)

## Waits for Later Steps

What the system holds on `master` and this branch does not have yet ([Rebuild_Plan](../../../Development_Phases/Rebuild_Plan.md#the-order)). What each mechanic waits for is in its own doc.

- **Who reads the result besides the letters:** the attacks ([M_Attack_Modifiers](../Combat/M_Attack_Modifiers.md), [M_Element_Effects](../Combat/M_Element_Effects.md)) with Combat, the forecast of a door ([M_Horde_Forecast](../Exploration/M_Horde_Forecast.md)) with Exploration.
