---
id: _Crafting_System
type: system
status: Draft
---

# Crafting System

> **Glossary:** [System](../../00_Overview/Glossary.md) · **Balancing:** [Crafting](../../06_Balancing/Crafting.md) · **Technical:** [_Crafting_Module](../../../Technical_Design/Crafting/_Crafting_Module.md)

## Overview

Turns two processed components into a finished weapon with exactly two stats, and gives it up to four modifiers. The stats stay deliberately simple: **Quality and Base Damage only** ([Vision › Locked Constraints](../../00_Overview/Vision.md#locked-constraints)); what a weapon does in a fight comes from its modifiers. Purpose and experience goals are in [F02_Weapon_Crafting](../../01_Features/F02_Weapon_Crafting.md).

## Mechanics

| ID | Summary | Status |
| --- | --- | --- |
| [M_Assembly](M_Assembly.md) | Foundation + payload on the bench, locked with a mallet | Draft |
| [M_Quality](M_Quality.md) | Quality, Base Damage, tiers and material attributes | Draft |
| [M_Weapon_Naming](M_Weapon_Naming.md) | Names generated from materials | Draft |
| [M_Weapon_Modifiers](M_Weapon_Modifiers.md) | Four groups of modifiers made from materials; two of them fade | Draft |

## Interactions

Components arrive from the [_Processing_System](../Processing/_Processing_System.md) carrying their Quality and material. [M_Assembly](M_Assembly.md) checks compatibility, [M_Quality](M_Quality.md) computes the weapon's stats, and [M_Weapon_Naming](M_Weapon_Naming.md) names it. [M_Weapon_Modifiers](M_Weapon_Modifiers.md) says what the weapon carries; combat reads that ([M_Attack_Modifiers](../Combat/M_Attack_Modifiers.md), [M_Element_Effects](../Combat/M_Element_Effects.md)), and the treatments among them fade with every expedition. Orders read the result ([M_Commission_Criteria](../Orders/M_Commission_Criteria.md)).

## Shared State

- **Component Quality and material** (set by processing, read here and by orders).
- **A weapon's modifiers and the life left in its treatments** (owned by [M_Weapon_Modifiers](M_Weapon_Modifiers.md)), read by combat and by the forecast ([M_Horde_Forecast](../Exploration/M_Horde_Forecast.md)).

## UI

- [UI_Assembly_Bench](../../05_UI/World/UI_Assembly_Bench.md)
