---
id: Inventory
type: balancing
system: Inventory
status: Draft
---

# Inventory Balancing

> **System:** [_Inventory_System](../02_Systems/Inventory/_Inventory_System.md)

Values marked `*` are initial values not yet validated by playtest.

**Contents:** [Player Inventory](#player-inventory) · [Clocks](#clocks) · [Mishaps](#mishaps)

## Player Inventory

Owner: [M_Inventory_Player](../02_Systems/Inventory/M_Inventory_Player.md)

| Parameter | Value | Notes |
| --- | --- | --- |
| Backpack, slot count | 24* | Six columns and four rows |
| Backpack, item filter | Any item |  |
| Weapon slots, slot count | 2 |  |
| Weapon slots, item filter | One takes a sword, the other a wand or a staff |  |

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

## Mishaps

Owner: [M_Item_Conditions](../02_Systems/Inventory/M_Item_Conditions.md#mishaps)

| Parameter | Value | Notes |
| --- | --- | --- |
| Sweeping up a pile | 1.5 s* |  |
| Burst | Throws everything within 3 m back by 4 m* | No damage |
