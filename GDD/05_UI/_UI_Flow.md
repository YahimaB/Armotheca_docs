---
id: _UI_Flow
type: ui-flow
status: Draft
---

# UI Flow

> **Overview:** [Glossary](../00_Overview/Glossary.md) · **Composition:** [UI Composition](../../Guidelines/UI_Composition.md) · **Technical:** [_UI_Module](../../Technical_Design/UI/_UI_Module.md)

Categories and element types follow [UI Composition §2](../../Guidelines/UI_Composition.md#2-categories). Most of *Armotheca*'s UI is diegetic.

## Flow

```mermaid
flowchart LR
    Play([Gameplay]) -->|face an object| Prompt[UI_Interaction_Prompt]
    Prompt -->|use mailbox board| Board[UI_Letter_Commission_Board]
    Board -->|pin letter| Pinned[UI_Pinned_Letter]
    Board -->|close| Play
    Prompt -->|use assembly bench| Bench[UI_Assembly_Bench]
    Bench --> Play
    Play -->|inside a realm| Pressure[UI_Realm_Pressure]
    Prompt -->|use the ledger| Ledger[Upgrade Ledger] --> Play
    Menu[Main menu] -->|host or continue| Lobby --> Play
    Menu -->|join| Join --> Lobby
    Play -->|Escape| Pause --> Settings --> Controls
    Play -->|ritual complete| Victory -->|Endless Prestige| Play
    Victory -->|leave| Menu
```

## Screens

| ID | Category | Shows | Status |
| --- | --- | --- | --- |
| [UI_Letter_Commission_Board](World/UI_Letter_Commission_Board.md) | Screens | Letter queue, dossier, pin and dispatch | Draft |
| [UI_Pinned_Letter](Hud/UI_Pinned_Letter.md) | Hud | Pinned letter criteria | Draft |
| [UI_Realm_Pressure](Hud/UI_Realm_Pressure.md) | Hud | Current Realm Pressure level | Draft |
| [UI_Assembly_Bench](World/UI_Assembly_Bench.md) | World | Sockets, preview, incompatibility | Draft |
| [UI_Interaction_Prompt](Hud/UI_Interaction_Prompt.md) | World | Button, verb, object, hold progress | Draft |

## Built Without a Doc

These exist in the white-block build and still need their own UI docs:

| Element | Category | Shows |
| --- | --- | --- |
| Main menu, Join, Lobby, Pause, Notice | Screens, Popups | Name, host or continue, start over, LAN search, direct address, ready state |
| Settings and Controls | Screens | Volumes, look, display, skip mini-games, colour vision, remapping of keyboard and gamepad |
| Vitals, treasury, backpack, hands | Hud | Health, equipped weapon, gold and reputation, carried items, downed countdown |
| Timing bar and gauge | Hud | Cursor with its good and perfect zones; heat with its target zone |
| Objective bar | Hud | Guardian name and health, or the running ritual phases |
| Upgrade Ledger | Screens | Current tier, next tier, price and what is missing |
| Victory | Screens | Recap of the campaign and the new Prestige rank |
| Object markers | World | Station progress, door state and price, mob health, player names |

The UI visual style (fonts, colours, icons) is set in [Visual Style](../../Guidelines/Art_Direction/Visual_Style.md).
