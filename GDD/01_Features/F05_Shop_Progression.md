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

Progression bridges everyday shop management and the campaign's climactic objective. Many simulation and tycoon games stagnate once wealth outpaces what there is to buy. *Armotheca* frames every commission, gold piece and reputation point as fuel toward a definitive goal — the forging of the [Uber-Weapon](F06_Uber_Weapon.md) — and makes progress visible through a technology tree of eight tiers, new stations, new weapon modifiers and new Magic Doors. Research is paid with weapons the team makes, so the way forward is always to build a better line, not to save up gold.

## Player Experience

- **Visual pride:** the workshop visibly grows from humble to luminous ([L00_Workshop](../04_Locations/L00_Workshop/L00_Workshop.md)).
- **Milestone anticipation:** each tier brings a new kind of matter to handle, and each research one new station or one new modifier to try at once.
- **Every tier is worth it:** three modifiers per tier, one of which changes how a weapon plays.
- **Paid in craft:** research costs pattern weapons, so the workshop's own output is what moves it forward.
- **Meaningful spending:** gold buys doors and goods, so expansion stays a choice rather than an automatic unlock.
- **Purpose-driven economy:** gold and rare materials keep their value up to the end of the campaign.

## References

- **Moonlighter:** direct shop upgrades funded by dungeon exploration.
- **PlateUp!:** layout evolution and technology upgrades between days.
- **Factorio (rocket launch):** a tangible macro-objective that unifies all production toward a finale.

## Mechanics

- [M_Currencies](../02_Systems/Progression/M_Currencies.md)
- [M_Research](../02_Systems/Progression/M_Research.md): the technology tree.
- [M_Door_Purchase](../02_Systems/Exploration/M_Door_Purchase.md)
- [M_Void_Merchant](../02_Systems/Progression/M_Void_Merchant.md): small purchases between the big ones.
- [M_Station_Building](../02_Systems/Processing/M_Station_Building.md): the stations the team could build; building itself comes later.

## Entities

- [E_Void_Merchant](../03_Entities/Props/Interactive/E_Void_Merchant/E_Void_Merchant.md): sells changing goods.
- [E_Magic_Door](../03_Entities/Props/Interactive/E_Magic_Door/E_Magic_Door.md): doors go on sale by tier.
- Researched stations: [_Prop_List › Stations of the Technology Tree](../03_Entities/Props/_Prop_List.md#stations-of-the-technology-tree). The [E_Great_Crucible](../03_Entities/Props/Workstations/E_Great_Crucible/E_Great_Crucible.md) stands outside the tree.

## Locations

- [L00_Workshop](../04_Locations/L00_Workshop/L00_Workshop.md): the rooms that open as the workshop grows.

## UI

- [UI_Void_Merchant](../05_UI/Screens/UI_Void_Merchant.md): the goods on the stall.
- [UI_Building_Menu](../05_UI/Screens/UI_Building_Menu.md): the stations and their costs.
- The technology tree and the Armoury's racks have no doc yet: [_UI_Flow › Screens](../05_UI/_UI_Flow.md#screens).

## Scope

| Item | MVP | Stretch |
| --- | --- | --- |
| The technology tree of eight tiers and door purchases | Yes | |
| Economy and reputation balancing | Yes | |
| Player-arranged workshop layout | | Open question in [M_Station_Building](../02_Systems/Processing/M_Station_Building.md) |

Which phase delivers what: [Development Roadmap](../../Development_Phases/Development_Roadmap.md).
