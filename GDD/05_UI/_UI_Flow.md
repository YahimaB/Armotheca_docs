---
id: _UI_Flow
type: ui-flow
status: Draft
---

# UI Flow

> **Overview:** [Glossary](../00_Overview/Glossary.md) · **Composition:** [UI Composition](../../Guidelines/UI_Composition.md) · **Technical:** [_UI_Module](../../Technical_Design/UI/_UI_Module.md)

Categories and element types follow [UI Composition §2](../../Guidelines/UI_Composition.md#2-categories).

## Flow

```mermaid
flowchart LR
    Menu[UI_Main_Menu] -->|host| Places[UI_Saved_Workshops] -->|continue, or begin| Lobby[UI_Lobby]
    Places -->|back| Menu
    Menu -->|join| Join[UI_Join] -->|joined| Lobby
    Lobby -->|the host starts| Play([Gameplay])
    Lobby -->|leave| Menu
    Play -->|face an object| Prompt[UI_Interaction_Prompt]
    Play -->|pause button| Pause[UI_Pause]
    Play -->|backpack button| Backpack[UI_Backpack]
    Backpack -->|close| Play
    Play -->|options button, several options| Options[UI_Options]
    Options -->|a row, or close| Play
    Play -->|options button at a storage| Storage[UI_Storage]
    Storage -->|close, or out of reach| Play
    Play -->|options button at the assembly bench| Bench[UI_Assembly_Bench]
    Bench -->|close, or out of reach| Play
    Options -->|Open, at a station that makes components| Station[UI_Station_Window]
    Station -->|close, or out of reach| Play
    Play -->|hold where a component is made| Timing[UI_Timing_Bar]
    Play -->|press at the mailbox| Letters[UI_Letter_Commission_Board]
    Letters -->|close, or out of reach| Play
    Play -->|press at the lectern| Tree[UI_Technology_Tree]
    Tree -->|close, or out of reach| Play
    Play -->|press at the merchant's stall| Merchant[UI_Void_Merchant]
    Merchant -->|close, or out of reach| Play
    Play -->|building button| Building[UI_Building_Menu]
    Building -->|build, or rearrange| Placing[UI_Placement_Preview]
    Placing -->|set down, or the building button| Play
    Building -->|helpers| Lines[UI_Lines]
    Lines -->|the building button| Play
    Building -->|close| Play
    Pause -->|resume| Play
    Pause -->|leave| Menu
    Menu --> Settings[UI_Settings]
    Pause --> Settings
    Settings --> Controls[UI_Controls]
    Play -->|the session ends| Menu
    Menu -.->|a reason| Notice[UI_Notice]
    Places -.->|a wait or a reason| Notice
    Join -.-> Notice
```

One screen is open at a time, and the back button returns to the one before it. [UI_Notice](Popups/UI_Notice.md) and the [UI_Messages](Hud/UI_Messages.md) lie over whatever is open.

## Screens

| ID | Shows | Status |
| --- | --- | --- |
| [UI_Main_Menu](Screens/UI_Main_Menu.md) | The player's name, hosting, and the ways to joining and the settings | Draft |
| [UI_Saved_Workshops](Screens/UI_Saved_Workshops.md) | The saved workshops: going on with one, beginning one, deleting one | Draft |
| [UI_Join](Screens/UI_Join.md) | The lobbies on the local network, and joining by address | Draft |
| [UI_Lobby](Screens/UI_Lobby.md) | Who is in the session, who is ready, and the start | Draft |
| [UI_Settings](Screens/UI_Settings.md) | Volume, look and display | Draft |
| [UI_Controls](Screens/UI_Controls.md) | Which button does what, and changing it | Draft |
| [UI_Pause](Screens/UI_Pause.md) | Resume, settings and leaving, over the running game | Draft |
| [UI_Backpack](Screens/UI_Backpack.md) | The backpack and the weapon slots; choosing weapons, dropping items | Draft |
| [UI_Options](Screens/UI_Options.md) | The options of a target that has several: at a station what it makes | Draft |
| [UI_Storage](Screens/UI_Storage.md) | A storage beside the backpack; taking and giving any stack | Draft |
| [UI_Station_Window](Screens/UI_Station_Window.md) | What lies in a station beside the backpack; picking the piece that goes in, and taking it back | Draft |
| [UI_Assembly_Bench](Screens/UI_Assembly_Bench.md) | The parts on the bench beside the backpack, and the weapon they would make | Draft |
| [UI_Letter_Commission_Board](Screens/UI_Letter_Commission_Board.md) | The letters beside the backpack; sending a weapon | Draft |
| [UI_Building_Menu](Screens/UI_Building_Menu.md) | What the team can build and what it costs, and the ways to rearranging and to the helpers | Draft |
| [UI_Technology_Tree](Screens/UI_Technology_Tree.md) | What the team can research beside the backpack; choosing, and giving a weapon | Draft |
| [UI_Void_Merchant](Screens/UI_Void_Merchant.md) | The goods on the merchant's stall; buying | Draft |
| [UI_Notice](Popups/UI_Notice.md) | A wait that can be cancelled, or why something ended | Draft |
| [UI_Interaction_Prompt](Hud/UI_Interaction_Prompt.md) | The target, what each input does there, hold progress | Draft |
| [UI_Weapon_Slots](Hud/UI_Weapon_Slots.md) | The two weapons a player keeps ready | Draft |
| [UI_Timing_Bar](Hud/UI_Timing_Bar.md) | When to let go for a good strike | Draft |
| [UI_Hud_Hints](Hud/UI_Hud_Hints.md) | The buttons of the backpack and of building | Draft |
| [UI_Pinned_Letter](Hud/UI_Pinned_Letter.md) | The letter a player has pinned | Draft |
| [UI_Treasury](Hud/UI_Treasury.md) | The gold and the reputation of the team | Draft |
| [UI_Messages](Hud/UI_Messages.md) | What has just happened to the team | Draft |
| [UI_Player_Name](World/UI_Player_Name.md) | The name above a teammate, in their colour | Draft |
| [UI_Station_Marker](World/UI_Station_Marker.md) | What a station makes, how far it is, or why it stands still | Draft |
| [UI_Mailbox_Marker](World/UI_Mailbox_Marker.md) | How many letters wait at the mailbox | Draft |
| [UI_Lectern_Marker](World/UI_Lectern_Marker.md) | What the team researches, above the lectern | Draft |
| [UI_Merchant_Marker](World/UI_Merchant_Marker.md) | When new goods come, above the stall | Draft |
| [UI_Placement_Preview](World/UI_Placement_Preview.md) | Where a station or a storage would stand, and whether it may | Draft |
| [UI_Lines](World/UI_Lines.md) | The lines of pixies and nixies, what flies along them, and the line that is being laid | Draft |
| [UI_Weapon_Modifiers](Widgets/UI_Weapon_Modifiers.md) | What a weapon or a component carries, in its details | Draft |

## Waits for Later Steps

What the flow holds on `master` and this branch does not have yet ([Rebuild_Plan](../../Development_Phases/Rebuild_Plan.md#the-order)).

- **The screens and displays of later systems** (realm pressure, door forecast, rig state): each with the system it shows.
- **What the build on `master` shows without a doc** (vitals, the objective bar, victory, object markers, the location name, hurt and fade overlays): each with its system, and then with a doc.
- **The art style of the interface** ([VFX and UI §2](../../Art_Direction/00_Basics/VFX_and_UI.md#2-interface)): the screens are flat panels in the default font until the owner of the game ends the white-block phase.
