---
id: Orders
type: balancing
system: Orders
status: Draft
---

# Orders Balancing

> **System:** [_Orders_System](../02_Systems/Orders/_Orders_System.md)

Values marked `*` are initial values not yet validated by playtest.

## Letter Rules

Owner: [M_Letter_Flow](../02_Systems/Orders/M_Letter_Flow.md)

| Parameter | Value | Notes |
| --- | --- | --- |
| Max simultaneous letters | 5 |  |
| Flawless delivery bonus | +50% gold |  |
| Gold multiplier by demanded tier | 0.7 / 1 / 1.6 / 2.4* | Crude to Flawless |
| Gold multiplier by payload | Base damage ÷ 20* | Only when the letter names a material; never below 1. An element is paid by the row for named modifiers |
| Time between letters | 25–45 s* |  |
| Gold multiplier per named modifier | 1 + 10% per tier of the modifier* | Element, Shape and Action alike |
| Simulated letters to Tier 2 / from there to Tier 3 | About 16 / 37 | Every letter delivered; from an automated test over 400 letters. The tiers are the cut workshop tiers |

## Client Archetypes

Owner: [_Client_Roster](../03_Entities/NPCs/Clients/_Client_Roster.md)

| Client | From reputation | Weight | Lifespan | Batch size | Gold before multipliers | Reputation | Reputation lost when missed |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [E_Adventurers_Guild](../03_Entities/NPCs/Clients/E_Adventurers_Guild/E_Adventurers_Guild.md) | 0 | 3* | 4–6 min* | 1 | 110–150* | 8–14* | 3* |
| [E_City_Garrison](../03_Entities/NPCs/Clients/E_City_Garrison/E_City_Garrison.md) | 0 | 1.5* | 7–10 min* | 2–4 | 125–155 per piece* | 14–22* | 8* |
| [E_SOS_Dispatch](../03_Entities/NPCs/Clients/E_SOS_Dispatch/E_SOS_Dispatch.md) | 0 | 0.9* | 150–200 s* | 1 | 270–340* | 6–12*, 1 Emergency Token | 0 |
| [E_Arcane_Academy](../03_Entities/NPCs/Clients/E_Arcane_Academy/E_Arcane_Academy.md) | 200 | 2* | 5–7 min* | 1 | 150–190* | 18–28* | 20*, also on a rejected weapon |
| [E_Eccentric_Collectors](../03_Entities/NPCs/Clients/E_Eccentric_Collectors/E_Eccentric_Collectors.md) | 800 | 1* | 6–9 min* | 1 | 90–120* | 16–26* | 0 |
| [E_Celestial_Court](../03_Entities/NPCs/Clients/E_Celestial_Court/E_Celestial_Court.md) | Prestige | 2.5* | 5–7 min* | 1 | 220–300* | 20–35* | 15*, also on a rejected weapon |

Weight: how often a client writes compared with the others that the reputation allows. The thresholds are those of the cut workshop tiers.

### Client Demands

| Client | Asks for at least | Names an element | Names a material | Names a Shape or an Action |
| --- | --- | --- | --- | --- |
| [E_Adventurers_Guild](../03_Entities/NPCs/Clients/E_Adventurers_Guild/E_Adventurers_Guild.md) | Standard | Never* | Never* | Never* |
| [E_City_Garrison](../03_Entities/NPCs/Clients/E_City_Garrison/E_City_Garrison.md) | Standard, all pieces alike | Never* | 40%* | Never* |
| [E_SOS_Dispatch](../03_Entities/NPCs/Clients/E_SOS_Dispatch/E_SOS_Dispatch.md) | Crude to Standard | 30%* | Never* | Never* |
| [E_Arcane_Academy](../03_Entities/NPCs/Clients/E_Arcane_Academy/E_Arcane_Academy.md) | Masterwork to Flawless | Always* | 20%* | Never* |
| [E_Eccentric_Collectors](../03_Entities/NPCs/Clients/E_Eccentric_Collectors/E_Eccentric_Collectors.md) | Standard to Masterwork | 50%* | Always* | 50%* |
| [E_Celestial_Court](../03_Entities/NPCs/Clients/E_Celestial_Court/E_Celestial_Court.md) | Masterwork to Flawless | Always* | 60%* | 50%* |

An element, a Shape or an Action is only ever named once the team has researched it ([M_Commission_Criteria](../02_Systems/Orders/M_Commission_Criteria.md)).

## UI Thresholds

Owner: [UI_Letter_Commission_Board](../05_UI/World/UI_Letter_Commission_Board.md)

| Parameter | Value | Notes |
| --- | --- | --- |
| SOS critical alert | < 60 s remaining |  |
