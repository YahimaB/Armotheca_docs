---
id: Inventory
type: balancing
system: Inventory
status: Draft
---

# Inventory Balancing

> **System:** [_Inventory_System](../02_Systems/Inventory/_Inventory_System.md)

Values marked `*` are initial values not yet validated by playtest.

The buffers, the leftover tray and the output slots of a station: [Processing › Stations](Processing.md#stations).

**Contents:** [Carry Model](#carry-model) · [Clocks](#clocks) · [Storage](#storage)

## Carry Model

Owner: [M_Carry_Model](../02_Systems/Inventory/M_Carry_Model.md)

| Parameter | Value | Notes |
| --- | --- | --- |
| Backpack slots | 24* | Any item; six columns and four rows |
| Weapon slots | 1 sword, 1 wand or staff |  |

## Clocks

Owner: [M_Material_States](../02_Systems/Inventory/M_Material_States.md)

How long a unit lasts once it leaves the station that made it. A walking player carries at about 3.4 m/s, a wisp flies at 4 m/s*.

| Clock | Time | What is left |
| --- | --- | --- |
| Hot | 45 s* | The plain metal |
| Cold | 60 s* | The plain steel or Shard; a frozen block turns back into its liquid |
| Charged | 60 s* | A plain Shard |
| A paste sets | 25 s* | A lump |
| A molten metal sets | 3 s* | A lump. About ten steps of a player |
| Bound smoke thins out | 45 s* | Nothing |
| An ember dies | 20 s* | Nothing |
| Blasting Powder beside a lit fire | 8 s* | It bursts |

## Storage

Owner: [M_Material_Storage](../02_Systems/Inventory/M_Material_Storage.md)

| Parameter | Value | Notes |
| --- | --- | --- |
| Raw Shelf | 60 units* | One raw |
| Rack | 12 units* | Solids |
| Lidded Pot | 4 units* | Pastes; the clock starts anew when a unit is taken out |
| Bin | 8 units* | Powders |
| Tank | 8 units* | A liquid or an essence* |
| Output slots of a store | 4* | Pixies and nixies on one store; the Raw Shelf too |
