---
id: E_SOS_Dispatch
type: entity
category: NPCs
status: Draft
---

# SOS Emergency Dispatch (The Adrenaline Spike)

> **Roster:** [_Client_Roster](../_Client_Roster.md) · **Technical:** [_Orders_Module › Data](../../../../../Technical_Design/Orders/_Orders_Module.md#data)

## Description & Role

Desperate calls for help, intercepted by magic from battles that are going on right now. They set off a rush.

## Behaviour & States

- **Demand:** any weapon, and hardly any Quality; now and then with an Element that would turn the fight.
- **Timing:** extreme time pressure.
- **Failure:** costs nothing. They perished or fled, and only the chance is lost.

### Voice

- "Something broke through the palisade. Anything we can fight with, right now!"
- "We hold the bridge with kitchen knives. Hurry!"

## Stats

Values: [Orders › Clients](../../../../06_Balancing/Orders.md#clients), [Demands](../../../../06_Balancing/Orders.md#demands).

## Outputs

Much more gold than a plain weapon is worth.

## UI

[UI_Letter_Commission_Board](../../../../05_UI/Screens/UI_Letter_Commission_Board.md): the colour of its letters is bright red.

## Appears In

- [F01_Commissions](../../../../01_Features/F01_Commissions.md)

## Waits for Later Steps

- **Emergency Tokens** beside the gold ([M_Currencies › Waits](../../../../02_Systems/Progression/M_Currencies.md#waits-for-later-steps)).
