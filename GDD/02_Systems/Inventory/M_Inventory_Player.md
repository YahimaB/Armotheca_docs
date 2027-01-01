---
id: M_Inventory_Player
type: mechanic
system: Inventory
status: Draft
---

# Player Inventory

> **System:** [_Inventory_System](_Inventory_System.md) · **Technical:** [_Inventory_Module › Player Inventory](../../../Technical_Design/Inventory/_Inventory_Module.md#player-inventory)

## Summary

A player has two inventories: the weapon slots and the backpack ([M_Inventory](M_Inventory.md)). Whatever a player takes goes into the backpack, and whatever a player gives comes out of it. Nothing is carried in the hands.

| Inventory | Slot count | Item filter | Clocks |
| --- | --- | --- | --- |
| Weapon slots | [Inventory › Player Inventory](../../06_Balancing/Inventory.md#player-inventory) | One takes a sword, the other a wand or a staff | A weapon has none |
| Backpack | [Inventory › Player Inventory](../../06_Balancing/Inventory.md#player-inventory) | Any item | Every clock runs |

**Contents:** [Weapon Slots](#weapon-slots) · [The Backpack](#the-backpack) · [Taking and Putting](#taking-and-putting) · [Materials in the Backpack](#materials-in-the-backpack) · [Losing Items](#losing-items)

## Weapon Slots

The weapon slots hold the weapons a player keeps ready. What a weapon in a slot does is told by the docs that use the slots.

- **One slot for a sword, and one for a wand or a staff.** A slot takes only a weapon of its kind.
- **A weapon in the backpack is cargo.** It is carried like any other item.
- **A weapon can be moved between its slot and the backpack.** A weapon that is already in the slot changes places with it.

## The Backpack

The backpack holds everything else a player has.

- **It takes any item,** one stack in each slot ([Materials in the Backpack](#materials-in-the-backpack)).
- **What a player has does not change how they move.**
- **A weapon a player picks up goes into the backpack,** not into a weapon slot: it may be meant for somebody else.
- **What sits in the backpack goes on setting and fading.** Every clock runs there ([M_Item_Conditions › When the Clock Runs](M_Item_Conditions.md#when-the-clock-runs)).

### A Larger Backpack

The team can buy a larger backpack for gold, so what a trip can bring home grows with the workshop.

- **An upgrade is the team's.** It is paid from the shared treasury ([M_Currencies](../Progression/M_Currencies.md)), and the backpack of every player grows by it, also of one who joins later.
- **It is bought at the merchant's stall** ([M_Void_Merchant › The Goods](../Progression/M_Void_Merchant.md#the-goods)). Every backpack grows at that moment, also one that is open.
- **Upgrades are bought in order,** each once. How many slots the backpack has after each, and what it costs: [Inventory › Backpack Upgrades](../../06_Balancing/Inventory.md#backpack-upgrades).
- **A backpack only grows.** No stack ever loses its slot.

## Taking and Putting

The backpack is the only way for a player to hold an item. Which button takes and which gives, and how many units: [M_Targeting › A Press](../Interaction/M_Targeting.md#a-press) and [A Hold](../Interaction/M_Targeting.md#a-hold).

### Taking

Whatever a player takes goes into the backpack, wherever it was: in another inventory or loose in the scene. With no room in the backpack nothing is taken, and the unit stays where it is.

### Putting

A player gives an item to whatever takes it. It takes from the first stack in the backpack that it accepts and has room for, and what it does not accept stays in the backpack. Something that is there to be filled, such as a storage ([M_Material_Storage](M_Material_Storage.md)), takes from every stack it accepts, as many units as it has room for.

### Dropping

A player can drop an item from the backpack: one unit of a stack, or the whole stack ([UI_Backpack](../../05_UI/Screens/UI_Backpack.md#input--navigation)). It lands in the scene inventory, in front of the player ([M_Inventory › The Scene Inventory](M_Inventory.md#the-scene-inventory)). Players pass items to one another this way, or through anything that holds items.

## Materials in the Backpack

Only a solid takes a backpack slot as it is. Every other unit of a material sits there in its material container ([M_Item › Material Containers](M_Item.md#material-containers)): a stack of a liquid is so many Phials.

Nothing a player does while moving gets a material out of the backpack: a powder leaves its Sack only when it is dropped ([M_Item_Conditions › Mishaps](M_Item_Conditions.md#mishaps)).

## Losing Items

What becomes of a player's items when the player cannot keep them.

- **A player who leaves the session takes everything with them.** The backpack and the weapon slots go with the character, and nothing is left in the scene. The workshop remembers both: a player who comes back has them again ([M_Workshop_Save › Players](../Progression/M_Workshop_Save.md#players)).

## Player Input

| Key | Gamepad | Action |
| --- | --- | --- |
| `I` | View button | Open and close the backpack |
| `Q` | West button | In the backpack: drop from the selected slot ([UI_Backpack](../../05_UI/Screens/UI_Backpack.md#input--navigation)) |

Both can be changed ([UI_Controls](../../05_UI/Screens/UI_Controls.md)).

## Tunable Parameters

Values: [Inventory › Player Inventory](../../06_Balancing/Inventory.md#player-inventory)

| Parameter | Meaning |
| --- | --- |
| Backpack slots | The slot count of the backpack at the start |
| Backpack upgrades | How many slots the backpack has after each upgrade, and the price in gold ([Inventory › Backpack Upgrades](../../06_Balancing/Inventory.md#backpack-upgrades)) |
| Weapon slots | The slot count of the weapon slots, and the weapon each one takes |
| Drop distance | How far in front of the player a dropped unit lands |

## UI

- [UI_Weapon_Slots](../../05_UI/Hud/UI_Weapon_Slots.md), [UI_Backpack](../../05_UI/Screens/UI_Backpack.md), [UI_Hud_Hints](../../05_UI/Hud/UI_Hud_Hints.md), [UI_Interaction_Prompt](../../05_UI/Hud/UI_Interaction_Prompt.md)

## Dependencies

- [M_Inventory](M_Inventory.md): what an inventory is, and the scene inventory that dropped units lie in.
- [M_Currencies](../Progression/M_Currencies.md): the treasury that pays for a larger backpack.
- [M_Item](M_Item.md): the stack a slot holds, and the material container a unit sits in.
- [M_Item_Conditions](M_Item_Conditions.md): the clocks that run in the backpack, and what a dropped powder leaves.

## Used By

- [M_Targeting](../Interaction/M_Targeting.md): which button takes and which gives.
- [M_Letter_Flow](../Orders/M_Letter_Flow.md#sending-a-weapon), [M_Research](../Progression/M_Research.md#giving-a-weapon): a weapon that is sent or given comes out of the backpack.
- [M_Void_Merchant](../Progression/M_Void_Merchant.md): what is bought goes into it.

## Waits for Later Steps

What the design of a player's inventories holds on `master` and this branch does not have yet ([Rebuild_Plan](../../../Development_Phases/Rebuild_Plan.md#the-order)).

- **What a weapon in a slot does:** only the weapons in the slots attack. With Combat.
- **A player who bleeds out in a realm** drops the backpack and keeps the weapon slots: with Combat.
- **Loose units that go into the backpack of a player who walks over them:** with the first thing that drops such units, in Exploration.
- **Emptying the backpack** into the Aether Chute and the supply hatch of a void room: with Exploration. Into a storage it is back ([M_Material_Storage › Filling and Taking](M_Material_Storage.md#filling-and-taking)).
