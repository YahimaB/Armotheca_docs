---
id: Inventory
type: balancing
system: Inventory
status: Draft
---

# Inventory Balancing

> **System:** [_Inventory_System](../02_Systems/Inventory/_Inventory_System.md)

Values marked `*` are initial values not yet validated by playtest.

**Contents:** [Player Inventory](#player-inventory) · [Backpack Upgrades](#backpack-upgrades) · [Scene Inventory](#scene-inventory) · [Storage](#storage) · [Clocks](#clocks) · [Stack Sizes](#stack-sizes) · [Mishaps](#mishaps)

## Player Inventory

Owner: [M_Inventory_Player](../02_Systems/Inventory/M_Inventory_Player.md)

| Parameter | Value | Notes |
| --- | --- | --- |
| Backpack, slot count | 16* | At the start |
| Backpack, item filter | Any item |  |
| Weapon slots, slot count | 2 |  |
| Weapon slots, item filter | One takes a sword, the other a wand or a staff |  |
| Drop distance | 1 m* | How far in front of the player a dropped unit lands |

## Backpack Upgrades

Owner: [M_Inventory_Player › A Larger Backpack](../02_Systems/Inventory/M_Inventory_Player.md#a-larger-backpack)

| Upgrade | Backpack, slot count | Gold price |
| --- | --- | --- |
| First | 20* | 500* |
| Second | 24* | 1,000* |
| Third | 28* | 2,000* |

- **Steps:** each adds one row of the backpack screen.
- **Prices:** the first costs half as much as the first door or void room that is bought, so it can be the first thing a team saves for; the second costs as much as that one, and the third as much as a later door ([Progression › Doors](Progression.md#doors), [Void Rooms](Progression.md#void-rooms)).

## Scene Inventory

Owner: [M_Inventory › The Scene Inventory](../02_Systems/Inventory/M_Inventory.md#the-scene-inventory)

| Parameter | Value | Notes |
| --- | --- | --- |
| Joining distance | 1 m* | A unit that lands joins a loose stack of equal units within it |
| Taking a loose stack | 0.5 s* | The hold that takes as many units as the backpack has room for |

## Storage

Owner: [M_Material_Storage](../02_Systems/Inventory/M_Material_Storage.md)

| Parameter | Value | Notes |
| --- | --- | --- |
| Raw Shelf, slot count | 12* | Far more than any other storage: it holds several raws |
| Rack, slot count | 4* |  |
| Lidded Pot, slot count | 4* |  |
| Bin, slot count | 4* |  |
| Tank, slot count | 4* |  |
| Filling a storage | 1 s* | The hold that gives everything the storage takes and has room for |

## Clocks

Owner: [M_Item_Conditions](../02_Systems/Inventory/M_Item_Conditions.md)

How long a unit lasts once it leaves the place that made it so.

| Clock | Time | What is left |
| --- | --- | --- |
| Hot | 45 s* | The plain metal |
| Cold | 60 s* | The plain steel or Shard; a frozen block turns back into its liquid |
| Charged | 60 s* | A plain Shard |
| A paste sets | 25 s* | A lump |
| A molten metal sets | 3 s* | A lump |
| Bound smoke thins out | 45 s* | Nothing |
| An ember dies | 20 s* | Nothing |

## Stack Sizes

Owner: [M_Item › Stack Size](../02_Systems/Inventory/M_Item.md#stack-size)

How many units of an item one stack holds. Take the first row that fits: the item's own, the state of a material, the kind of anything else. A material that is a name for another one with a condition has the stack size of that one.

| Items | Stack size |
| --- | --- |
| Harvest Rig | 1* |
| Solid | 20* |
| Powder | 10* |
| Paste | 5* |
| Vapour | 5* |
| Liquid | 5* |
| Essence | 5* |
| Molten | 1* |
| Flame | 1* |
| Helper | 5* |
| Component | 1 |
| Weapon | 1 |
| Letter | 1 |
| Catalyst | 1 |

## Mishaps

Owner: [M_Item_Conditions › Mishaps](../02_Systems/Inventory/M_Item_Conditions.md#mishaps)

| Parameter | Value | Notes |
| --- | --- | --- |
| Sweeping up a pile | 1.5 s* | The hold that takes a pile of powder back into its Sacks |
| Burst reach | 3 m* | What lies loose within it is thrown |
| Burst throw | 4 m* | Straight away from the burst. No damage |
