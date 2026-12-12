---
id: Orders
type: balancing
system: Orders
status: Draft
---

# Orders Balancing

> **System:** [_Orders_System](../02_Systems/Orders/_Orders_System.md)

Values marked `*` are initial values not yet validated by playtest. Docs link here by table anchor and never repeat the value.

## Letter Rules

Owner: [M_Letter_Flow](../02_Systems/Orders/M_Letter_Flow.md)

| Parameter | Value | Notes |
| --- | --- | --- |
| Max simultaneous letters | 5 |  |
| Flawless delivery bonus | +50% gold |  |
| Letter lifespan range | 90 s (SOS) to 360 s (Guild) | Conflicts with per-archetype timings below |

## Client Archetypes

Owner: [_Client_Roster](../03_Entities/NPCs/Clients/_Client_Roster.md)

| ID | Lifespan | Batch size | Reward | Failure penalty |
| --- | --- | --- | --- | --- |
| [E_Adventurers_Guild](../03_Entities/NPCs/Clients/E_Adventurers_Guild/E_Adventurers_Guild.md) | 4–6 min | 1 | Moderate gold, Guild rep | Low (mild / negligible rep loss) |
| [E_Arcane_Academy](../03_Entities/NPCs/Clients/E_Arcane_Academy/E_Arcane_Academy.md) | — | 1 | High gold, rare blueprints | High (severe rep loss) |
| [E_City_Garrison](../03_Entities/NPCs/Clients/E_City_Garrison/E_City_Garrison.md) | — | 2–4 | Bulk gold bonus | Medium |
| [E_SOS_Dispatch](../03_Entities/NPCs/Clients/E_SOS_Dispatch/E_SOS_Dispatch.md) | 60–120 s | 1 | 2.5x standard gold (2x–3x in the old Master GDD), Emergency Tokens | None (expires) |
| [E_Eccentric_Collectors](../03_Entities/NPCs/Clients/E_Eccentric_Collectors/E_Eccentric_Collectors.md) | — | 1 | Modest gold, Uber-Weapon blueprints, Prismatic Catalysts | Weapon rejected |

Source conflicts to resolve: SOS lifespan (60–120 s here vs 90 s in Letter Rules), Guild lifespan (4–6 min vs 360 s), SOS gold (2.5x vs 2x–3x). The example reward on the board mockup (450 G, +35 rep, −50 rep) is illustrative.

### Implemented Values

The current build uses these numbers; they also settle the conflicts above for now.

| Client | From tier | Lifespan | Gold before multipliers | Reputation | Reputation lost when missed | Asks for at least |
| --- | --- | --- | --- | --- | --- | --- |
| Adventurers Guild | 1 | 4–6 min* | 110–150* | 8–14* | 3* | Standard |
| City Garrison | 1 | 7–10 min* | 125–155 per piece* | 14–22* | 8* | Standard, 2–4 alike |
| SOS Dispatch | 1 | 150–200 s* | 270–340* | 6–12*, 1 Emergency Token | 0 | Crude to Standard |
| Arcane Academy | 2 | 5–7 min* | 150–190* | 18–28* | 20*, also on a rejected weapon | Masterwork to Flawless and an element |
| Eccentric Collectors | 2 | 6–9 min* | 90–120* | 16–26* | 0 | A named material |
| Celestial Court | Prestige | 5–7 min* | 220–300* | 20–35* | 15*, also on a rejected weapon | Masterwork to Flawless and an element |

| Parameter | Value | Notes |
| --- | --- | --- |
| Gold multiplier by demanded tier | 0.7 / 1 / 1.6 / 2.4* | Crude to Flawless |
| Gold multiplier by payload | Base damage ÷ 20* | Only when the letter names an element or material; never below 1 |
| Time between letters | 25–45 s* |  |
| Simulated letters to Tier 2 / from there to Tier 3 | About 16 / 37 | Every letter delivered; from an automated test over 400 letters |

## UI Thresholds

Owner: [UI_Letter_Commission_Board](../05_UI/World/UI_Letter_Commission_Board.md)

| Parameter | Value | Notes |
| --- | --- | --- |
| SOS critical alert | < 60 s remaining |  |
