---
id: E_Eccentric_Collectors
type: entity
category: NPCs
status: Draft
---

# Eccentric Collectors (The Milestone Givers)

> **Roster:** [_Client_Roster](../_Client_Roster.md) · **Technical:** [_Orders_Module › Data](../../../../../Technical_Design/Orders/_Orders_Module.md#data)

## Description & Role

Interdimensional oligarchs who want something nobody else has.

## Behaviour & States

- **Demand:** any weapon, but always of a certain material, and often with certain modifiers.
- **Timing:** they can wait a little.
- **Failure:** costs nothing. They had no doubt that it would be difficult.

### Voice

- "Everyone at the soirée owns one of steel. How dreary. You will do better."
- "I have a wall, a lamp and an empty hook. You have the rest."
- "It need not be useful. It must, however, be *exactly* this."

## Stats

Values: [Orders › Clients](../../../../06_Balancing/Orders.md#clients), [Demands](../../../../06_Balancing/Orders.md#demands).

## Outputs

Good gold and reputation.

## UI

[UI_Letter_Commission_Board](../../../../05_UI/Screens/UI_Letter_Commission_Board.md): the colour of its letters is violet.

## Appears In

- [F01_Commissions](../../../../01_Features/F01_Commissions.md)

## Waits for Later Steps

- **Blueprints and catalysts for the Uber-Weapon** beside the gold, which make their letters milestones of the campaign; until then they pay more gold ([M_Currencies › Waits](../../../../02_Systems/Progression/M_Currencies.md#waits-for-later-steps)).
- **Rare mob parts and unusual materials** in what they ask for: with the realms that give them.

## Open Questions

- How do the "Prismatic Catalysts" of the Collectors relate to the four Primordial Catalysts dropped by Apex Guardians ([E_Primordial_Catalyst](../../../Items/Catalysts/E_Primordial_Catalyst/E_Primordial_Catalyst.md))?
