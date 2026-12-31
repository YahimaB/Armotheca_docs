---
id: _Progression_System
type: system
status: Draft
---

# Progression System

> **Glossary:** [System](../../00_Overview/Glossary.md) · **Technical:** [_Progression_Module](../../../Technical_Design/Progression/_Progression_Module.md)

## Overview

What the team earns together, and what that opens up. On this branch it is the shared treasury only: Orders pays into it, and the systems that sell something will take from it.

## Mechanics

| ID | Summary | Status |
| --- | --- | --- |
| [M_Currencies](M_Currencies.md) | Gold and reputation of the team | Draft |

## Shared State

- **Gold and reputation** (owned by [M_Currencies](M_Currencies.md)): one amount of each for the whole team.

## UI

- [UI_Treasury](../../05_UI/Hud/UI_Treasury.md)

## Waits for Later Steps

What the system holds on `master` and this branch does not have yet ([Rebuild_Plan](../../../Development_Phases/Rebuild_Plan.md#the-order)).

- **Research** ([M_Research](M_Research.md)): the technology tree that unlocks stations and modifiers. With step 14.
- **The feature** [F05_Shop_Progression](../../01_Features/F05_Shop_Progression.md), which says what progression is for: with research.
- **What gold buys, and saving:** what [M_Currencies](M_Currencies.md#waits-for-later-steps) waits for.
- **The Void Merchant** ([M_Void_Merchant](M_Void_Merchant.md)): with step 15.
