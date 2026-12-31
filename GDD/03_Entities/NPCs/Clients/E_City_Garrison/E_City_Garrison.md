---
id: E_City_Garrison
type: entity
category: NPCs
status: Draft
---

# City Garrison (The Mass Contractors)

> **Roster:** [_Client_Roster](../_Client_Roster.md) · **Technical:** [_Orders_Module › Data](../../../../../Technical_Design/Orders/_Orders_Module.md#data)

## Description & Role

Quartermasters supplying frontline battalions. Pushes the workshop into thinking in series: make all hilts first, then all blades.

## Behaviour & States

- **Demand:** several swords in one letter ([M_Letter_Flow › Several Pieces](../../../../02_Systems/Orders/M_Letter_Flow.md#several-pieces)), now and then all with the same named material.
- **Timing:** long, for many pieces.
- **Failure:** a missed order is remembered.

### Voice

- "The wall guard changes next week. The same blade for every hand, if you please."
- "Bulk order by decree of the quartermaster. Payment when the last piece arrives."

## Stats

Values: [Orders › Clients](../../../../06_Balancing/Orders.md#clients), [Demands](../../../../06_Balancing/Orders.md#demands).

## Outputs

One large payment when the last piece arrives.

## UI

[UI_Letter_Commission_Board](../../../../05_UI/Screens/UI_Letter_Commission_Board.md): the colour of its letters is brick red.

## Appears In

- [F01_Commissions](../../../../01_Features/F01_Commissions.md)
