---
id: Transport
type: balancing
system: Transport
status: Draft
---

# Transport Balancing

> **System:** [_Transport_System](../02_Systems/Transport/_Transport_System.md)

Values marked `*` are initial values not yet validated by playtest.

How long the Spirit Stand takes for a helper: [Processing › Stations](Processing.md#stations). How fast an imp works: [Processing › Imps](Processing.md#imps).

**Contents:** [Helpers](#helpers) · [Lines](#lines)

## Helpers

Owner: [M_Helpers](../02_Systems/Transport/M_Helpers.md), [M_Material_Transport › Perches](../02_Systems/Transport/M_Material_Transport.md#perches)

| Parameter | Value | Notes |
| --- | --- | --- |
| Merging | 2 into 1* | Equal helpers; gives the next tier |
| Perches, product of a station | 2* |  |
| Perches, leftover tray | 1* |  |
| Perches, storage | 4* |  |

## Lines

Owner: [M_Material_Transport](../02_Systems/Transport/M_Material_Transport.md)

Pixies and nixies share all values.

| Parameter | Tier 1 | Tier 2 | Tier 3 | Notes |
| --- | --- | --- | --- | --- |
| Units a minute | 10* | 15* | 20* | Keeps up with a work of 6 s, 4 s and 3 s or longer |
| Reach in cells | 4* | 7* | 10* | From middle to middle |
| Flight speed of a wisp in metres a second | 4* | 4* | 4* | Fast enough that every wisp has arrived before the next one starts |
