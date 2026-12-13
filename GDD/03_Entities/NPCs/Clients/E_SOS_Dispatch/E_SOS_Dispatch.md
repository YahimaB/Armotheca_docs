---
id: E_SOS_Dispatch
type: entity
category: NPCs
status: Draft
---

# SOS Emergency Dispatch (The Adrenaline Spike)

> **Roster:** [_Client_Roster](../_Client_Roster.md) · **Technical:** [_Orders_Module › Data](../../../../../Technical_Design/Orders/_Orders_Module.md#data)

## Description & Role

Desperate distress calls magically intercepted from ongoing battles. High-urgency letters that trigger frantic coordination.

## Behaviour & States

- **Demand pattern:** any weapon, often an elemental counter: *"A cave troll is breaking our line! Send something that burns, now!"*
- **Timing:** extreme time pressure.
- **Expiry:** no penalty — they perished or fled; only the opportunity is lost.

## Stats

Values: [Orders › Client Archetypes](../../../../06_Balancing/Orders.md#client-archetypes), [Client Demands](../../../../06_Balancing/Orders.md#client-demands).

## Outputs

A gold multiplier over standard pay and Emergency Tokens, used for instant workshop buffs ([M_Currencies](../../../../02_Systems/Progression/M_Currencies.md)).

## UI

[UI_Letter_Commission_Board](../../../../05_UI/World/UI_Letter_Commission_Board.md): flashing crimson trim and the SOS critical alert.

## Appears In

- [F01_Commissions](../../../../01_Features/F01_Commissions.md)
