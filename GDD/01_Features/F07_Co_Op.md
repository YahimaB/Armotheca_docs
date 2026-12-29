---
id: F07_Co_Op
type: feature
status: Draft
priority: Must
owner:
milestone: Phase 1
pillars: [Cooperative Synergy]
---

# Co-op (1–4 Players)

> **Hub:** [_Feature_List](_Feature_List.md) · **Technical:** [_Networking_Module](../../Technical_Design/Networking/_Networking_Module.md)

## Purpose

*Armotheca* is built around a high-communication loop between workshop artisans and expedition foragers. 1–4 players share one workshop in player-hosted Steam sessions with drop-in / drop-out, and solo play is the same game with one player. Co-op is not a mode but a property of every mechanic: shared objects, cooperative stations, revives and expedition membership all assume more than one pair of hands.

## Player Experience

- **Teamwork through shared objects:** some stations and nodes go faster with helpers, rewarding coordination.
- **Hand-offs:** items pass between players by the floor, the stations, the stores, the racks and the drop-chute.
- **Nobody waits:** any player can work any bench or open another door, so roles stay flexible (see [Core_Loop › Pacing](../00_Overview/Core_Loop.md#pacing--anti-downtime)).

## Mechanics

- [M_Continuous_Interaction](../02_Systems/Interaction/M_Continuous_Interaction.md): cooperative and exclusive stations.
- [M_Instant_Interaction](../02_Systems/Interaction/M_Instant_Interaction.md): dropping, placing and taking, which is how items pass between players.
- [M_Health_And_Downed](../02_Systems/Combat/M_Health_And_Downed.md): revives.
- [M_Door_Lifecycle](../02_Systems/Exploration/M_Door_Lifecycle.md): expedition membership and re-entry.
- [M_Forging_Ritual](../02_Systems/Endgame/M_Forging_Ritual.md): scales to the number of players.

## Entities

- [E_Player](../03_Entities/Player/E_Player/E_Player.md)

## Locations

- All locations.

## UI

- Lobby and join screens: [_UI_Flow › Built Without a Doc](../05_UI/_UI_Flow.md#built-without-a-doc).

## Scope

| Item | MVP | Stretch |
| --- | --- | --- |
| Networked host + clients from the first week, Steam lobby join, disconnect / rejoin | Yes | |
| Co-op hardening for 2–4 players | Yes | |
| Host migration | | Open decision in the [Technical Overview](../../Technical_Design/Technical_Overview.md#5-open-technical-decisions) |

Which phase delivers what: [Development Roadmap](../../Development_Phases/Development_Roadmap.md).
