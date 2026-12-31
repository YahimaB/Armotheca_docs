---
id: M_Assembly
type: mechanic
system: Crafting
status: Draft
---

# Assembly (2-Piece Modular)

> **System:** [_Crafting_System](_Crafting_System.md) · **Technical:** [_Processing_Module › The Bench](../../../Technical_Design/Processing/_Processing_Module.md#the-bench), [_Crafting_Module › Joining](../../../Technical_Design/Crafting/_Crafting_Module.md#joining)

## Summary

A player joins exactly one foundation and one payload into a weapon at the assembly bench: both parts go in, and a hold hammers them together.

**Contents:** [Foundation and Payload](#foundation-and-payload) · [What the Bench Takes](#what-the-bench-takes) · [Using the Bench](#using-the-bench) · [The Weapon](#the-weapon)

## Foundation and Payload

| Weapon | Foundation | Payload |
| --- | --- | --- |
| **Sword** (one hand) | Hilt | Blade |
| **Wand** (one hand) | Short Shaft | Core |
| **Staff** (two hands) | Long Shaft | Core |

- **The foundation** says which weapon it becomes and how long its treatments last ([M_Weapon_Modifiers › Treatments](M_Weapon_Modifiers.md#treatments)).
- **The payload** sets its Base Damage ([M_Quality](M_Quality.md)).

## What the Bench Takes

The bench has a slot for the foundation, a slot for the payload and an output for the weapon ([M_Inventory › Inventories](../Inventory/M_Inventory.md#inventories)). Each slot holds one component.

- **An empty bench takes any component.**
- **Once one lies there, the bench takes only what makes a weapon with it.** With a Hilt on the bench a Core stays in the backpack. So nothing that does not fit ever has to be given back.
- **Two components that carry a modifier of the same group do not fit** either ([M_Weapon_Modifiers › Carrying Modifiers](M_Weapon_Modifiers.md#carrying-modifiers)).
- **The parts decide the weapon.** Nobody sets the bench to one.
- **A part can be taken back** in the window until the hammering begins. From then on both are in the job, also when the player lets go ([M_Material_Processing › A Job](../Processing/M_Material_Processing.md#a-job)).

## Using the Bench

The bench is a station that wants hands, and it is used like one ([M_Material_Processing › Using a Station](../Processing/M_Material_Processing.md#using-a-station)), with one difference: its options button opens a window, as at a storage.

| Input | What it does |
| --- | --- |
| Press interact | Takes the finished weapon. Where none lies, gives the first component of the backpack that fits |
| Hold interact | Hammers the two parts together |
| Options button | Opens the window ([UI_Assembly_Bench](../../05_UI/Screens/UI_Assembly_Bench.md)): the parts on the bench beside the backpack, and the weapon they would make. Here a player picks which Blade goes in, and takes a part back |

- **A weapon is always joined by a player:** no helper and no other station does it.
- **It has no timing.** The Quality was decided when the parts were made.
- **The weapon in the output has to be taken** before the next one can be made.
- **The bench stands from the start** and needs no research.

## The Weapon

- **It carries everything its two parts carry:** their stocks, the average of their Quality and their modifiers.
- **It cannot be taken apart.** A finished weapon can still get another modifier ([M_Weapon_Modifiers › Working One In](M_Weapon_Modifiers.md#working-one-in)).
- **It goes into the backpack** like any item, and from there into its weapon slot ([M_Inventory_Player › Weapon Slots](../Inventory/M_Inventory_Player.md#weapon-slots)).

## Tunable Parameters

Values: [Crafting › Assembly](../../06_Balancing/Crafting.md#assembly)

## Feedback

- **What lies on the bench is seen on it:** the foundation on one side, the payload on the other, the weapon in the output.
- **Above the bench stands what it would make** once both parts lie there, and until then which part is missing ([UI_Station_Marker](../../05_UI/World/UI_Station_Marker.md)).

## UI

- [UI_Assembly_Bench](../../05_UI/Screens/UI_Assembly_Bench.md), [UI_Station_Marker](../../05_UI/World/UI_Station_Marker.md), [UI_Interaction_Prompt](../../05_UI/Hud/UI_Interaction_Prompt.md)

## Dependencies

- Components: [E_Blade](../../03_Entities/Items/Components/E_Blade/E_Blade.md), [E_Core](../../03_Entities/Items/Components/E_Core/E_Core.md), [E_Hilt](../../03_Entities/Items/Components/E_Hilt/E_Hilt.md), [E_Short_Shaft](../../03_Entities/Items/Components/E_Short_Shaft/E_Short_Shaft.md), [E_Long_Shaft](../../03_Entities/Items/Components/E_Long_Shaft/E_Long_Shaft.md).
- [E_Assembly_Bench](../../03_Entities/Props/Workstations/E_Assembly_Bench/E_Assembly_Bench.md): where it happens.
- [M_Continuous_Interaction](../Interaction/M_Continuous_Interaction.md): the hold.
- [M_Weapon_Modifiers](M_Weapon_Modifiers.md): what two parts must not both carry.

## Used By

- [F02_Weapon_Crafting](../../01_Features/F02_Weapon_Crafting.md)

## Waits for Later Steps

- **The mallet, the locking animation and their sound:** with the art and with Feedback.
