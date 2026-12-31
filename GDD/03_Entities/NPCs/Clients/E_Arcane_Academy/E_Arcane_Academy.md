---
id: E_Arcane_Academy
type: entity
category: NPCs
status: Draft
---

# Arcane Academy (The Perfectionists)

> **Roster:** [_Client_Roster](../_Client_Roster.md) · **Technical:** [_Orders_Module › Data](../../../../../Technical_Design/Orders/_Orders_Module.md#data)

## Description & Role

Elitist scholars and archmages researching planar anomalies. Plenty of time, but uncompromising standards: the counterpoint to a frantic SOS.

## Behaviour & States

- **Demand:** a wand or a staff of high Quality, always with an Element, now and then of a named material.
- **Timing:** enough to work carefully.
- **Failure:** no tolerance. A weapon that is not what the letter says costs as much reputation as a missed letter.

### Voice

- "The enclosed specification is not a suggestion. We shall measure."
- "Our last supplier sent something *adequate*. Do not be our last supplier."
- "The faculty expects a flawless discharge under laboratory conditions. Kindly do not improvise."

## Stats

Values: [Orders › Clients](../../../../06_Balancing/Orders.md#clients), [Demands](../../../../06_Balancing/Orders.md#demands).

## Outputs

High gold, and a lot of reputation.

## UI

[UI_Letter_Commission_Board](../../../../05_UI/Screens/UI_Letter_Commission_Board.md): the colour of its letters is pale blue.

## Appears In

- [F01_Commissions](../../../../01_Features/F01_Commissions.md)

## Waits for Later Steps

- **Research blueprints** beside the gold ([M_Currencies › Waits](../../../../02_Systems/Progression/M_Currencies.md#waits-for-later-steps)).
