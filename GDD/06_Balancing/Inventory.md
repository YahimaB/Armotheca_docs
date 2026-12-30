---
id: Inventory
type: balancing
system: Inventory
status: Draft
---

# Inventory Balancing

> **System:** [_Inventory_System](../02_Systems/Inventory/_Inventory_System.md)

Values marked `*` are initial values not yet validated by playtest.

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

## Waits for Later Steps

The tables of the player inventory and of the mishaps of where a unit is (sweeping up a pile, a burst) return with Inventory ([Rebuild_Plan](../../Development_Phases/Rebuild_Plan.md#the-order)).
