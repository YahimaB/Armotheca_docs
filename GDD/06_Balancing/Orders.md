---
id: Orders
type: balancing
system: Orders
status: Draft
---

# Orders Balancing

> **System:** [_Orders_System](../02_Systems/Orders/_Orders_System.md)

Values marked `*` are initial values not yet validated by playtest.

**Contents:** [Letter Rules](#letter-rules) · [Clients](#clients) · [Demands](#demands) · [Pay](#pay) · [UI Thresholds](#ui-thresholds)

## Letter Rules

Owner: [M_Letter_Flow](../02_Systems/Orders/M_Letter_Flow.md)

| Parameter | Value | Notes |
| --- | --- | --- |
| Letters on the board, one player | 2* |  |
| Letters on the board, each further player | 1* | So 5 for a full team |
| Time to the first letter | 3 s* | From the start of the session |
| Time to the next letter | 25–45 s* | From the last one that came or left |
| Lifespan of the first letter | 10 min* | A new player makes a first sword in it without knowing the way |

## Clients

Owner: [_Client_Roster](../03_Entities/NPCs/Clients/_Client_Roster.md)

| Client | From reputation | Weight | Lifespan | Pieces | Gold per piece | Reputation | Lost when missed | Lost when rejected |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [E_Adventurers_Guild](../03_Entities/NPCs/Clients/E_Adventurers_Guild/E_Adventurers_Guild.md) | 0 | 3* | 240–360 s* | 1 | 110–150* | 8–14* | 3* | 0 |
| [E_City_Garrison](../03_Entities/NPCs/Clients/E_City_Garrison/E_City_Garrison.md) | 0 | 1.5* | 420–600 s* | 2–4* | 125–155* | 14–22* | 8* | 0 |
| [E_SOS_Dispatch](../03_Entities/NPCs/Clients/E_SOS_Dispatch/E_SOS_Dispatch.md) | 0 | 0.9* | 150–200 s* | 1 | 270–340* | 6–12* | 0 | 0 |
| [E_Arcane_Academy](../03_Entities/NPCs/Clients/E_Arcane_Academy/E_Arcane_Academy.md) | 60* | 2* | 300–420 s* | 1 | 150–190* | 18–28* | 20* | 20* |
| [E_Eccentric_Collectors](../03_Entities/NPCs/Clients/E_Eccentric_Collectors/E_Eccentric_Collectors.md) | 150* | 1* | 360–540 s* | 1 | 200–260* | 16–26* | 0 | 0 |

- **From reputation:** the first two thresholds are low, so that a session without saving meets every client: about 5 and 12 fulfilled letters. They may rise again when saving is back.
- **Weight:** how often a client writes, compared with the others that the reputation allows.
- **Gold per piece** is what the client pays before [Pay](#pay) multiplies it. The Collectors get more than on `master` for as long as they give nothing but gold and reputation.
- **Reputation** is for the whole letter, however many pieces it asks for.

## Demands

Owner: [M_Commission_Criteria](../02_Systems/Orders/M_Commission_Criteria.md)

| Client | Weapons | Asks for at least | Names an Element | Names a Shape or an Action | Names a material |
| --- | --- | --- | --- | --- | --- |
| [E_Adventurers_Guild](../03_Entities/NPCs/Clients/E_Adventurers_Guild/E_Adventurers_Guild.md) | Sword, Wand | Standard | 0%* | 0%* | 0%* |
| [E_City_Garrison](../03_Entities/NPCs/Clients/E_City_Garrison/E_City_Garrison.md) | Sword | Standard | 0%* | 0%* | 40%* |
| [E_SOS_Dispatch](../03_Entities/NPCs/Clients/E_SOS_Dispatch/E_SOS_Dispatch.md) | Sword, Wand, Staff | Crude–Standard | 30%* | 0%* | 0%* |
| [E_Arcane_Academy](../03_Entities/NPCs/Clients/E_Arcane_Academy/E_Arcane_Academy.md) | Wand, Staff | Masterwork–Flawless | 100%* | 0%* | 20%* |
| [E_Eccentric_Collectors](../03_Entities/NPCs/Clients/E_Eccentric_Collectors/E_Eccentric_Collectors.md) | Sword, Wand, Staff | Standard–Masterwork | 50%* | 50%* | 100%* |

Each of the three chances is drawn by itself. A named material is that of the foundation or of the payload, equally often; a Shape is named as often as an Action.

## Pay

Owner: [M_Letter_Flow › Pay](../02_Systems/Orders/M_Letter_Flow.md#pay)

The gold of a letter is the gold per piece of its client, times the pieces, times all of these, rounded to 5.

| Parameter | Value | Notes |
| --- | --- | --- |
| Multiplier of the tier it asks for: Crude | 0.7* |  |
| Multiplier of the tier it asks for: Standard | 1* |  |
| Multiplier of the tier it asks for: Masterwork | 1.6* |  |
| Multiplier of the tier it asks for: Flawless | 2.4* |  |
| Base Damage that pays the plain price | 20* | A letter that names the material of the payload pays its [Base Damage](Crafting.md#payload-damage) divided by this, and never less than the plain price. A named timber pays nothing extra |
| Added for each named modifier | +25%* | Element, Shape and Action alike |
| Bonus for Flawless work | +50% | Of the gold of the letter, rounded to 5 as well |

## UI Thresholds

Owner: [UI_Letter_Commission_Board](../05_UI/Screens/UI_Letter_Commission_Board.md)

| Parameter | Value | Notes |
| --- | --- | --- |
| A letter runs out | < 60 s left | Its time is marked |

## Waits for Later Steps

- **The Celestial Court** and what prestige adds to the pay: with Endgame.
- **Emergency Tokens of the SOS Dispatch:** with the first thing they can be spent on.
- **More pay for a modifier of a higher tier of the technology tree:** with Research, which brings the tiers.
- **How many letters lead to which tier,** measured by a test on `master`: with Research.
