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

> **Hub:** [_Feature_List](_Feature_List.md) · **Technical:** [_Networking_Module › The Session](../../Technical_Design/Networking/_Networking_Module.md#the-session), [The Lobby](../../Technical_Design/Networking/_Networking_Module.md#the-lobby)

## Purpose

*Armotheca* is built around a high-communication loop between workshop artisans and expedition foragers. 1–4 players share one workshop in a session that one of them hosts, with drop-in / drop-out, and solo play is the same game with one player. Co-op is not a mode but a property of every mechanic: shared objects and jobs that go faster together all assume more than one pair of hands.

## Player Experience

- **Teamwork through shared objects:** some jobs go faster when several players hold them, rewarding coordination.
- **Told apart at a glance:** a player's colour shows in the lobby and above their character.
- **Nobody waits:** a player who joins late walks into the running game.

## The Session

A session is one team's shared game: one player hosts it and up to three guests join. These rules say who is in it and when it starts.

- **The host brings the workshop:** one that is saved on their machine, or a new one ([M_Workshop_Save](../02_Systems/Progression/M_Workshop_Save.md)).
- **The lobby** is where a team gathers before the game ([UI_Lobby](../05_UI/Screens/UI_Lobby.md)).
- **Every player in a session has a colour of their own.** They get it when they join and keep it until they leave; then it is free for the next player.
- **A guest says when they are ready** and can take it back. The host is ready from the start.
- **The game may start when everybody is ready.** A host alone may always start. Only the host starts the game.
- **A player can join while the game runs** and appears in the workshop with the others.
- **A guest who leaves** frees their place and takes what they had with them ([M_Inventory_Player › Losing Items](../02_Systems/Inventory/M_Inventory_Player.md#losing-items)), and the others play on. Whoever comes back to the same workshop has it again. **When the host leaves,** the session ends for everybody, and each guest is told why.
- **A full session, or one that runs another version of the game,** turns a joining player away with the reason.
- **Nobody stops the game for the others.** A player who opens a screen only stops playing themself ([UI_Pause](../05_UI/Screens/UI_Pause.md)).

## Mechanics

- [M_Continuous_Interaction](../02_Systems/Interaction/M_Continuous_Interaction.md): jobs that several players hold together, and jobs for one player at a time.
- [M_Instant_Interaction](../02_Systems/Interaction/M_Instant_Interaction.md): a use that changes an object for everyone.
- [M_Inventory_Player](../02_Systems/Inventory/M_Inventory_Player.md#dropping): players pass items to one another by dropping them.
- [M_Material_Storage](../02_Systems/Inventory/M_Material_Storage.md): what one player puts into a storage, another takes out.
- [M_Station_Building](../02_Systems/Building/M_Station_Building.md): anybody builds and moves, and nobody is stopped in their work by it.
- [M_Material_Processing](../02_Systems/Processing/M_Material_Processing.md): one loads a station and another works it, and some are worked faster by two.

- [M_Research](../02_Systems/Progression/M_Research.md): the team chooses together what it works for, and anybody pays into it.

## Entities

- [E_Player](../03_Entities/Player/E_Player/E_Player.md)

## UI

- [UI_Main_Menu](../05_UI/Screens/UI_Main_Menu.md): hosting, and the way to joining.
- [UI_Saved_Workshops](../05_UI/Screens/UI_Saved_Workshops.md): which workshop the host brings.
- [UI_Join](../05_UI/Screens/UI_Join.md): finding a lobby on the local network, or joining by address.
- [UI_Lobby](../05_UI/Screens/UI_Lobby.md): who is here, readiness and the start.
- [UI_Player_Name](../05_UI/World/UI_Player_Name.md): the name above a teammate, in their colour.
- [UI_Notice](../05_UI/Popups/UI_Notice.md): why a session ended or a join failed.

## Scope

| Item | MVP | Stretch |
| --- | --- | --- |
| Networked host + clients from the first week, Steam lobby join, disconnect / rejoin | Yes | |
| Co-op hardening for 2–4 players | Yes | |
| Host migration | | Open decision in the [Technical Overview](../../Technical_Design/Technical_Overview.md#5-open-technical-decisions) |

Which phase delivers what: [Development Roadmap](../../Development_Phases/Development_Roadmap.md).

## Waits for Later Steps

What the feature holds on `master` and this branch does not have yet ([Rebuild_Plan](../../Development_Phases/Rebuild_Plan.md#the-order)).

- **Hand-offs through things that hold items:** the weapon racks and the drop-chute, each with its system. Storages and stations are back.
- **Revives:** with Combat.
- **Expedition membership and re-entry:** with Exploration.
- **The forging ritual that scales to the number of players:** with Endgame.
- **Steam sessions:** a session is found on the local network or joined by address until then ([_Networking_Module › Not Built](../../Technical_Design/Networking/_Networking_Module.md#not-built)).
