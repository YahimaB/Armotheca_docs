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
    Prompt -->|use the stall| Market[UI_Void_Merchant] --> Play
    Play -->|I| Backpack[UI_Backpack] --> Play
    Play -->|B| Building[UI_Building_Menu] --> Play
    Menu[Main menu] -->|host or continue| Lobby --> Play
    Menu -->|join| Join --> Lobby
    Play -->|Escape| Pause --> Settings --> Controls
    Play -->|ritual complete| Victory -->|Endless Prestige| Play
    Victory -->|leave| Menu
```

## Screens

| ID | Shows | Status |
| --- | --- | --- |
| [UI_Letter_Commission_Board](World/UI_Letter_Commission_Board.md) | Letter queue, dossier, pin and dispatch | Draft |
| [UI_Pinned_Letter](Hud/UI_Pinned_Letter.md) | Pinned letter criteria | Draft |
| [UI_Realm_Pressure](Hud/UI_Realm_Pressure.md) | Current Realm Pressure level | Draft |
| [UI_Assembly_Bench](World/UI_Assembly_Bench.md) | Sockets, preview, incompatibility | Draft |
| [UI_Void_Merchant](Screens/UI_Void_Merchant.md) | Goods, prices, discounts and the time until new ones come | Draft |
| [UI_Interaction_Prompt](Hud/UI_Interaction_Prompt.md) | Button, verb, object, hold progress | Draft |
| [UI_Weapon_Slots](Hud/UI_Weapon_Slots.md) | The four weapon slots and their keys | Draft |
| [UI_Hud_Hints](Hud/UI_Hud_Hints.md) | Keys of the backpack and the building menu | Draft |
| [UI_Backpack](Screens/UI_Backpack.md) | Weapon slots, hands and the backpack grid | Draft |
| [UI_Building_Menu](Screens/UI_Building_Menu.md) | Stations, what they take and what they cost | Draft |

## Built Without a Doc

These exist in the white-block build and still need their own UI docs. The category of messages and overlays is an open question in [UI Composition §9](../../Guidelines/UI_Composition.md#9-open-questions).

| Element | Category | Shows |
| --- | --- | --- |
| Main menu, Join, Lobby, Pause, Notice | Screens, Popups | Name, host or continue, start over, LAN search, direct address, ready state |
| Settings and Controls | Screens | Volumes, look, display, skip mini-games, colour vision, remapping of keyboard and gamepad |
| Vitals, treasury, hands | Hud | Health, the weapon in the hands, gold and reputation, the carried item, downed countdown |
| Timing bar and gauge | Hud | Cursor with its good and perfect zones; heat with its target zone |
| Objective bar | Hud | Guardian name and health, or the running ritual phases |
| Upgrade Ledger | Screens | Current tier, next tier, price and what is missing |
| Victory | Screens | Recap of the campaign and the new Prestige rank |
| Object markers | World | Station progress, door state and price, mob health, player names, stock on shelves, number of letters at the mailbox, the tier a closed room needs |
| Messages | Undecided | Short notices: letters, deliveries, rejections, rising pressure, chaos modifiers |
| Location name and controls hint | Hud | Where the player is; the most important keys |
| Hurt and fade overlays | Undecided | A hit taken; hiding a change of place |

The UI visual style (fonts, colours, icons) is set in [VFX and UI §2](../../Art_Direction/00_Basics/VFX_and_UI.md#2-interface).
