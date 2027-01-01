---
id: F05_Shop_Progression
type: feature
status: Draft
priority: Must
owner:
milestone: Phase 3
pillars: [Tangible Endgame Aspiration]
---

# Shop Progression (Research)

> **Hub:** [_Feature_List](_Feature_List.md) · **Technical:** [_Module_Map › Features](../../Technical_Design/_Module_Map.md#features)

## Purpose

Progression gives the daily work of the workshop a goal. Many tycoon games run dry once there is more money than things to buy. Here every letter, every piece of gold and every weapon leads on along a technology tree of eight tiers, with new stations and new weapon modifiers, and in the end to the forging of the [Uber-Weapon](F06_Uber_Weapon.md). Research is paid with weapons the team makes, so the way forward is always to build a better line, not to save up gold.

## Player Experience

- **Visual pride:** the workshop visibly grows: more stations on its floor, and more weapons on the racks of the Armoury.
- **Milestone anticipation:** each tier brings a new kind of matter to handle, and each research one new station or one new modifier to try at once.
- **Every tier is worth it:** three modifiers per tier, one of which changes how a weapon plays.
- **Paid in craft:** research costs pattern weapons, so the workshop's own output is what moves it forward.
- **Meaningful spending:** gold buys raws, stations and a larger backpack, so expansion stays a choice rather than an automatic unlock.
- **It goes on tomorrow:** a workshop is saved, and a friend who comes back finds their things.
- **Purpose-driven economy:** gold and rare materials keep their value up to the end of the campaign.

## References

- **Moonlighter:** direct shop upgrades funded by dungeon exploration.
- **PlateUp!:** layout evolution and technology upgrades between days.
- **Factorio (rocket launch):** one great thing to build that all production works for.

## Mechanics

- [M_Currencies](../02_Systems/Progression/M_Currencies.md): gold and reputation.
- [M_Research](../02_Systems/Progression/M_Research.md): the technology tree.
- [M_Void_Merchant](../02_Systems/Progression/M_Void_Merchant.md): raws, and small purchases between the big ones.
- [M_Workshop_Save](../02_Systems/Progression/M_Workshop_Save.md): a workshop that goes on.
- [M_Station_Building](../02_Systems/Building/M_Station_Building.md): building what is researched.
- [M_Inventory_Player › A Larger Backpack](../02_Systems/Inventory/M_Inventory_Player.md#a-larger-backpack): what the team saves for.

## Entities

- [E_Void_Merchant](../03_Entities/Props/Interactive/E_Void_Merchant/E_Void_Merchant.md): the stall.
- Researched stations: [_Prop_List › Stations](../03_Entities/Props/_Prop_List.md#stations).

## UI

- [UI_Technology_Tree](../05_UI/Screens/UI_Technology_Tree.md): what to research next, and paying for it.
- [UI_Void_Merchant](../05_UI/Screens/UI_Void_Merchant.md): the goods on the stall.
- [UI_Building_Menu](../05_UI/Screens/UI_Building_Menu.md): the stations and what they cost.
- [UI_Saved_Workshops](../05_UI/Screens/UI_Saved_Workshops.md): which workshop to go on with.

## Scope

| Item | MVP | Stretch |
| --- | --- | --- |
| The technology tree of eight tiers, the Void Merchant and door purchases | Yes | |
| Economy and reputation balancing | Yes | |
| Player-arranged workshop layout ([M_Station_Building](../02_Systems/Building/M_Station_Building.md)) | Yes | |

Which phase delivers what: [Development Roadmap](../../Development_Phases/Development_Roadmap.md).

## Waits for Later Steps

What the feature holds on `master` and this branch does not have yet ([Rebuild_Plan](../../Development_Phases/Rebuild_Plan.md#the-order)).

- **Magic Doors** that gold buys ([M_Door_Purchase](../02_Systems/Exploration/M_Door_Purchase.md)), and the rooms of the workshop that open as it grows: with Exploration.
- **The Great Crucible,** which stands outside the tree: with Endgame.
