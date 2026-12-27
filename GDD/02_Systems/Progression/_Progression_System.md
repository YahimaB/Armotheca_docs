---
id: _Progression_System
type: system
status: Draft
---

# Progression System

> **Glossary:** [System](../../00_Overview/Glossary.md) · **Balancing:** [Progression](../../06_Balancing/Progression.md) · **Technical:** [_Progression_Module](../../../Technical_Design/Progression/_Progression_Module.md)

## Overview

Gold earned from commissions buys Magic Doors and goods from the Void Merchant. Research, paid with pattern weapons the team makes, unlocks stations and weapon modifiers along a technology tree of eight tiers. Purpose and experience goals are in [F05_Shop_Progression](../../01_Features/F05_Shop_Progression.md).

## Mechanics

| ID | Summary | Status |
| --- | --- | --- |
| [M_Currencies](M_Currencies.md) | Gold, reputation, Emergency Tokens, blueprints and catalysts | Draft |
| [M_Research](M_Research.md) | A technology tree of eight tiers, paid with pattern weapons | Draft |
| [M_Workshop_Tiers](M_Workshop_Tiers.md) | Three tiers with upgrade requirements and unlocks; replaced by M_Research | Cut |
| [M_Void_Merchant](M_Void_Merchant.md) | A stall with a few changing goods, some of them cheaper | Draft |

## Interactions

A tier of the technology tree puts doors **on sale**; each door is then bought separately with gold ([M_Door_Purchase](../Exploration/M_Door_Purchase.md)). A research unlocks a station for building ([M_Station_Building](../Processing/M_Station_Building.md)) or a modifier for making ([M_Weapon_Modifiers](../Crafting/M_Weapon_Modifiers.md)). What gates the Uber-Weapon, the Apex Arenas, the clients and the rooms, now that the workshop tiers are cut: [M_Research › What the Workshop Tiers Gated](M_Research.md#what-the-workshop-tiers-gated).

## Shared State

- **Treasury and reputation** (owned by [M_Currencies](M_Currencies.md)): shared by the team.
- **What is researched** (owned by [M_Research](M_Research.md)): read by doors, station building, modifier making, letter generation and the Void Merchant.

## UI

- [UI_Void_Merchant](../../05_UI/Screens/UI_Void_Merchant.md)
- The technology tree and the Armoury's racks have no doc yet: [_UI_Flow › Screens](../../05_UI/_UI_Flow.md#screens).
