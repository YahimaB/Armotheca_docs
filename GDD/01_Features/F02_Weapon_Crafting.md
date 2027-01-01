---
id: F02_Weapon_Crafting
type: feature
status: Draft
priority: Must
owner:
milestone: Phase 1
pillars: [Modular Craftsmanship, Cooperative Synergy]
---

# Weapon Crafting (Station Chains, 2-Piece Assembly & Modifiers)

> **Hub:** [_Feature_List](_Feature_List.md) · **Technical:** [_Module_Map › Features](../../Technical_Design/_Module_Map.md#features)

## Purpose

Crafting is the tactile core of workshop life. Raw materials hauled from expeditions cannot go straight onto a weapon: they pass through chains of magical stations, and nearly every new station adds a kind of matter to handle (molten metal that sets, charge that leaks, smoke that drifts off) and stations that feed on what earlier tiers make. Weapons are still built from **exactly two components**, joined by hand, which avoids the combinatorial explosion and UI fatigue of 5+ part forging. Depth comes from the **modifiers** a weapon carries: up to four, one per group, each made at the end of a chain. Two of the groups fade and are put on again, so the workshop is never done with the team's own weapons.

## Player Experience

- **New toys and new problems:** new stations bring new modifiers to try on a weapon, and a new state or condition of matter that has to be moved and kept alive.
- **Many ways to carry:** an ingot goes into the backpack as it is, a paste and a molten metal have to be hurried, a powder must not be dropped.
- **Chains that make sense:** a result follows from what went in. Smoke bound into a rune leaps on to the next enemy; a wire spring kicks the target back.
- **Better stock, same part:** a new metal, essence or timber makes a better Blade, Core or shaft at the first stations, so the oldest lines are rebuilt and not only added to.
- **Old lines stay busy:** Charcoal from the first hour still feeds the melt and the powder mill at the end.
- **Tactile satisfaction:** laying a blade and a hilt on the bench and hammering them together feels rewarding.
- **Physical choreography:** players move purposefully around the workshop, hurrying heated ingots to the anvil before they cool, pumping the forge and turning timber at the spindle.
- **Readable combinatorics:** players look at a letter and immediately deduce which two parts are needed (*Wraith Core + Willow Short Shaft = Wraith Willow Wand*).
- **Mastery through feel:** skilled players learn the rhythm of each station and produce Flawless components, with only a small timing bar to guide them.
- **Quality differentiation:** careful strikes raise Quality, which decides which clients accept the weapon and how much they pay.
- **Role collaboration:** one player forges blades while another works hilts; one pumps the forge while another strikes the anvil.

## References

- **The Legend of Zelda: Tears of the Kingdom (Fuse):** intuitive 2-part composition with predictable inheritance.
- **Potion Craft:** component properties combine without UI clutter; physical stirring, heating and grinding to precise targets.
- **Factorio, Satisfactory:** a technology tree whose every tier is a new logistics problem, and old products that feed new ones.
- **Alchemy Factory:** a fantasy factory whose stations are read at a glance.
- **PlateUp! / Overcooked:** multi-step pipelines (chop → cook → plate) and physical placement of prepared parts.
- **Kingdom Come: Deliverance (sharpening):** timing-dependent smithing that gives weight to the craft.
- **Ale & Tale Tavern:** hands-on station interactions involving carrying, stirring and cleaning.
- **Monster Hunter:** monster-derived materials visibly defining weapon identity.

## Mechanics

- [M_Material_Processing](../02_Systems/Processing/M_Material_Processing.md): the stations, their recipes and leftovers, and how a component is made.
- [M_Processing_Mini_Game](../02_Systems/Processing/M_Processing_Mini_Game.md): the strikes that set Quality.
- [M_Quality](../02_Systems/Crafting/M_Quality.md): the two weapon stats, stocks and Quality tiers.
- [M_Assembly](../02_Systems/Crafting/M_Assembly.md): joining foundation and payload.
- [M_Weapon_Naming](../02_Systems/Crafting/M_Weapon_Naming.md): names of weapons and components.
- [M_Weapon_Modifiers](../02_Systems/Crafting/M_Weapon_Modifiers.md): the four groups, what each modifier is made from, and fading treatments.
- [M_Item](../02_Systems/Inventory/M_Item.md), [M_Item_Conditions](../02_Systems/Inventory/M_Item_Conditions.md): the units, states and clocks a chain has to handle.
- [M_Material_Storage](../02_Systems/Inventory/M_Material_Storage.md): where a material waits between two stations.
- [M_Station_Building](../02_Systems/Building/M_Station_Building.md): which stations and storages the team has, and how it arranges them.
- [M_Helpers](../02_Systems/Transport/M_Helpers.md), [M_Material_Transport](../02_Systems/Transport/M_Material_Transport.md): helpers that work a station and carry materials along lines, so that a chain runs by itself.
- [M_Inventory](../02_Systems/Inventory/M_Inventory.md), [M_Inventory_Player](../02_Systems/Inventory/M_Inventory_Player.md): every place an item can be, and the backpack that carries parts between them.
- [M_Targeting](../02_Systems/Interaction/M_Targeting.md), [M_Instant_Interaction](../02_Systems/Interaction/M_Instant_Interaction.md), [M_Continuous_Interaction](../02_Systems/Interaction/M_Continuous_Interaction.md): the inputs at a station and at the bench.

## Entities

- Stations: [_Prop_List › Stations](../03_Entities/Props/_Prop_List.md#stations), and the [E_Assembly_Bench](../03_Entities/Props/Workstations/E_Assembly_Bench/E_Assembly_Bench.md).
- Raws, leftovers and materials: [_Item_List › Materials](../03_Entities/Items/_Item_List.md#materials).
- Components: [E_Blade](../03_Entities/Items/Components/E_Blade/E_Blade.md), [E_Core](../03_Entities/Items/Components/E_Core/E_Core.md), [E_Hilt](../03_Entities/Items/Components/E_Hilt/E_Hilt.md), [E_Short_Shaft](../03_Entities/Items/Components/E_Short_Shaft/E_Short_Shaft.md), [E_Long_Shaft](../03_Entities/Items/Components/E_Long_Shaft/E_Long_Shaft.md).
- Weapons: [E_Sword](../03_Entities/Items/Weapons/E_Sword/E_Sword.md), [E_Wand](../03_Entities/Items/Weapons/E_Wand/E_Wand.md), [E_Staff](../03_Entities/Items/Weapons/E_Staff/E_Staff.md).

## Locations

- [L00_Workshop](../04_Locations/L00_Workshop/L00_Workshop.md): the Workshop Hall and the void rooms of its tower.

## UI

- [UI_Assembly_Bench](../05_UI/Screens/UI_Assembly_Bench.md): choosing the parts, and the weapon they would make.
- [UI_Timing_Bar](../05_UI/Hud/UI_Timing_Bar.md): when to strike.
- [UI_Weapon_Modifiers](../05_UI/Widgets/UI_Weapon_Modifiers.md): what a weapon carries.
- [UI_Building_Menu](../05_UI/Screens/UI_Building_Menu.md), [UI_Placement_Preview](../05_UI/World/UI_Placement_Preview.md): building a station and finding its place.
- [UI_Lines](../05_UI/World/UI_Lines.md): which helper sends where.
- [UI_Options](../05_UI/Screens/UI_Options.md): choosing what a station makes.
- [UI_Station_Marker](../05_UI/World/UI_Station_Marker.md), [UI_Interaction_Prompt](../05_UI/Hud/UI_Interaction_Prompt.md): what a station does and what each input would do.

## Scope

| Item | MVP | Stretch |
| --- | --- | --- |
| Assembly bench with swords, wands and staves | Yes | |
| The technology tree with its stations, materials and modifiers | Yes | |
| Alternate recipes from the operations the tree leaves out | | [Operation_Pool](../00_Overview/Operation_Pool.md) |
| Further weapon stats | | Not planned: modifiers carry the depth |

Which phase delivers what: [Development Roadmap](../../Development_Phases/Development_Roadmap.md).

## Waits for Later Steps

What the feature links on `master` and this branch does not have yet ([Rebuild_Plan](../../Development_Phases/Rebuild_Plan.md#the-order)).

- **What a weapon is good for in a fight:** with Combat. What clients want of it: [F01_Commissions](F01_Commissions.md).
- **The technology tree** that unlocks stations, works and modifiers ([M_Research](../02_Systems/Progression/M_Research.md)): with Progression.
