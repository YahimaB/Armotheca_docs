---
id: _Client_Roster
type: roster
status: Draft
---

# Client Roster

> **Overview:** [Glossary](../../../00_Overview/Glossary.md) · **Balancing:** [Orders › Clients](../../../06_Balancing/Orders.md#clients) · **Technical:** [_Orders_Module › Data](../../../../Technical_Design/Orders/_Orders_Module.md#data)

## Overview

Clients never appear in person; they are factions that send commission letters ([F01_Commissions](../../../01_Features/F01_Commissions.md)). What makes one client different from another:

- **what it asks for** ([M_Commission_Criteria](../../../02_Systems/Orders/M_Commission_Criteria.md), [Orders › Demands](../../../06_Balancing/Orders.md#demands));
- **from which reputation on it writes, how long its letters wait, what they pay and what a failure costs** ([Orders › Clients](../../../06_Balancing/Orders.md#clients));
- **its voice and its colour,** which are in its doc. Each has a few texts of its own, and a letter shows one of them.

## Roster

| ID | Name | What it is for | Status |
| --- | --- | --- | --- |
| [E_Adventurers_Guild](E_Adventurers_Guild/E_Adventurers_Guild.md) | Adventurers Guild | Steady, simple work | Draft |
| [E_City_Garrison](E_City_Garrison/E_City_Garrison.md) | City Garrison | Several pieces at once | Draft |
| [E_SOS_Dispatch](E_SOS_Dispatch/E_SOS_Dispatch.md) | SOS Emergency Dispatch | A rush | Draft |
| [E_Arcane_Academy](E_Arcane_Academy/E_Arcane_Academy.md) | Arcane Academy | High Quality, and no mistakes | Draft |
| [E_Eccentric_Collectors](E_Eccentric_Collectors/E_Eccentric_Collectors.md) | Eccentric Collectors | Certain materials and modifiers | Draft |

## Waits for Later Steps

- **The Celestial Court** ([E_Celestial_Court](E_Celestial_Court/E_Celestial_Court.md)), the most demanding client, who writes only after the campaign: with Endgame.
