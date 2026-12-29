---
id: M_Inventory_Player
type: mechanic
system: Inventory
status: Draft
---

# Player Inventory

> **System:** [_Inventory_System](_Inventory_System.md) · **Technical:** [_Inventory_Module › Player Inventory](../../../Technical_Design/Inventory/_Inventory_Module.md#player-inventory)

## Summary

A player has a player inventory with two groups of slots: the weapon slots and the backpack ([M_Inventory](M_Inventory.md)). Whatever a player takes goes into the backpack, and whatever a player gives comes out of it. Nothing is carried in the hands.

| Group of slots | Slot count | Item filter | Clocks |
| --- | --- | --- | --- |
| Weapon slots | Two | One takes a sword, the other a wand or a staff | A weapon has none |
| Backpack | [Inventory › Player Inventory](../../06_Balancing/Inventory.md#player-inventory) | Any item | Every clock runs |

**Contents:** [Weapon Slots](#weapon-slots) · [The Backpack](#the-backpack) · [Taking and Putting](#taking-and-putting) · [Materials in the Backpack](#materials-in-the-backpack) · [Losing Items](#losing-items)

## Weapon Slots

The weapon slots hold the weapons a player keeps ready. What a weapon in a slot does is told by the docs that use the slots ([Used By](#used-by)).

- **Two slots:** one for a sword, and one for a wand or a staff. A slot takes only a weapon of its kind.
- **A weapon in the backpack is cargo.** It is carried like any other item.
- **A weapon can be moved between its slot and the backpack.** A weapon that is already in the slot changes places with it.

## The Backpack

The backpack holds everything else a player has.

- **It takes any item,** one unit in each slot ([Materials in the Backpack](#materials-in-the-backpack)).
- **A weapon a player picks up goes into the backpack,** not into a weapon slot: it may be meant for somebody else.
- **What sits in the backpack goes on setting and fading.** Every clock runs there ([M_Item_Conditions › Clocks](M_Item_Conditions.md#clocks)).

## Taking and Putting

The backpack is the only way for a player to hold an item, so every taking ends in it and every giving starts from it.

### Taking

Whatever a player takes goes into a free backpack slot, wherever it was: in another inventory or loose in the scene. With a full backpack nothing is taken, and the unit stays where it is.

Some loose units go into the backpack of a player who walks over them. What drops them says so.

### Putting

A player gives an item to whatever takes it. It takes the first item in the backpack that it accepts, and what it does not accept stays in the backpack. Something that is there to be filled can take many at once: as many items as it has room for.

### Dropping

A player can drop an item from the backpack. It lands in the scene inventory, in front of the player ([M_Inventory › The Scene Inventory](M_Inventory.md#the-scene-inventory)). Players pass items to one another this way, or through anything that holds items.

### Emptying the Backpack

The backpack can be emptied into the [E_Aether_Chute](../../03_Entities/Props/Interactive/E_Aether_Chute/E_Aether_Chute.md) in a realm, onto the storage shelves in the workshop, and into the supply hatch of a void room, one item at a time or all at once. Only what the receiver accepts leaves the backpack:

- the workshop's shelves take raw resources;
- the void room's supply hatch takes raw resources and materials;
- the chute takes everything.

What goes through the supply hatch lands on the room's raw shelves, in a store that holds the same material, or on the floor behind the door in its material container. The way back is through the door, in a backpack.

## Materials in the Backpack

Only a solid takes a backpack slot as it is. Every other unit of a material takes its slot in its material container, one unit in each ([M_Item › Material Containers](M_Item.md#material-containers)).

- **A powder can be spilled.** A player who sprints, jumps or rolls with a Sack in the backpack spills it as a pile on the floor ([M_Item_Conditions › Mishaps](M_Item_Conditions.md#mishaps)).

## Losing Items

What becomes of a player's items when the player cannot keep them.

- **A player who leaves the session** drops the backpack and the weapon slots where they stood.
- **Weapons in the slots are not cargo.** Where only the backpack is dropped, they stay with the player.
- **What is dropped lies in the scene inventory,** and its clock runs on there ([M_Inventory › The Scene Inventory](M_Inventory.md#the-scene-inventory)).

## Player Input

| Key | Gamepad | Action |
|---|---|---|
| `I` | View button | Open the backpack |

## Tunable Parameters

Values: [Inventory › Player Inventory](../../06_Balancing/Inventory.md#player-inventory)

| Parameter | Meaning |
| --- | --- |
| Backpack slots | The slot count of the backpack |
| Weapon slots | The slot count of the weapon slots, and the weapon each one takes |

## UI

- [UI_Weapon_Slots](../../05_UI/Hud/UI_Weapon_Slots.md), [UI_Backpack](../../05_UI/Screens/UI_Backpack.md), [UI_Hud_Hints](../../05_UI/Hud/UI_Hud_Hints.md), [UI_Interaction_Prompt](../../05_UI/Hud/UI_Interaction_Prompt.md)

## Dependencies

- [M_Inventory](M_Inventory.md): what an inventory is, and the scene inventory that dropped units lie in.
- [M_Item](M_Item.md): the unit a slot holds, and the material container it takes its slot in.
- [M_Item_Conditions](M_Item_Conditions.md): the clocks that run in the backpack, and what a spilled powder leaves.

## Used By

- [M_Auto_Attack](../Combat/M_Auto_Attack.md): only the weapons in the slots attack, and why a player has two of them.
- [M_Health_And_Downed](../Combat/M_Health_And_Downed.md): a player who bleeds out in a realm drops the backpack and keeps the weapon slots.
- [M_Targeting](../Interaction/M_Targeting.md): which button takes and which gives.
- [F02_Weapon_Crafting](../../01_Features/F02_Weapon_Crafting.md), [F03_Expeditions](../../01_Features/F03_Expeditions.md)

## Open Questions

- Backpack size: fixed, or upgradable through shop progression?
- A receiver takes the first item it accepts. Is that enough where a backpack holds several items that fit, for example two weapons for one order, units for two works of one station, or a pixie beside the units meant for the station?
- Powder spills when its carrier sprints, jumps or rolls, and a backpack may hold several Sacks. Do all of them spill, and is the rule still fair?
