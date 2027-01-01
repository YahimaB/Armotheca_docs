---
id: _Progression_System
type: system
status: Draft
---

# Progression System

> **Glossary:** [System](../../00_Overview/Glossary.md) · **Balancing:** [Progression](../../06_Balancing/Progression.md) · **Technical:** [_Progression_Module](../../../Technical_Design/Progression/_Progression_Module.md)

## Overview

What the team earns together, what that opens up, and that none of it is lost. Letters pay gold and reputation. Gold buys stations, raws and a larger backpack. Weapons the team makes pay for research, which unlocks stations and modifiers along a technology tree. What it is for: [F05_Shop_Progression](../../01_Features/F05_Shop_Progression.md).

## Mechanics

| ID | Summary | Status |
| --- | --- | --- |
| [M_Currencies](M_Currencies.md) | Gold and reputation of the team | Draft |
| [M_Research](M_Research.md) | The technology tree, paid with pattern weapons | Draft |
| [M_Void_Merchant](M_Void_Merchant.md) | A stall with all raws and a few changing goods | Draft |
| [M_Workshop_Save](M_Workshop_Save.md) | What is kept of a workshop, and several of them | Draft |

## Interactions

- **Research opens, gold buys:** a research lets a station be built, and gold and raws pay for it ([M_Station_Building](../Building/M_Station_Building.md)).
- **Research decides what the merchant brings,** and letters ask only for what the team can make of it ([M_Commission_Criteria](../Orders/M_Commission_Criteria.md#only-what-the-team-can-make)).
- **Every good weapon is wanted twice:** by a client who pays gold, and by the Armoury.

## Shared State

- **Gold and reputation** (owned by [M_Currencies](M_Currencies.md)): one amount of each for the whole team.
- **What is researched** (owned by [M_Research](M_Research.md)): read by building, by the stations, by letters and by the merchant.

## UI

- [UI_Treasury](../../05_UI/Hud/UI_Treasury.md), [UI_Technology_Tree](../../05_UI/Screens/UI_Technology_Tree.md), [UI_Lectern_Marker](../../05_UI/World/UI_Lectern_Marker.md), [UI_Void_Merchant](../../05_UI/Screens/UI_Void_Merchant.md), [UI_Merchant_Marker](../../05_UI/World/UI_Merchant_Marker.md), [UI_Saved_Workshops](../../05_UI/Screens/UI_Saved_Workshops.md)

## Waits for Later Steps

What waits is told by each mechanic: [M_Currencies](M_Currencies.md#waits-for-later-steps), [M_Research](M_Research.md#waits-for-later-steps). The cut mechanic `M_Workshop_Tiers` stays on `master`.
