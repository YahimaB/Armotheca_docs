---
id: UI_Letter_Commission_Board
type: ui
category: Screens
status: Draft
---

# Letter Commission Board

> **Flow:** [_UI_Flow](../_UI_Flow.md) · **Technical:** [_UI_Module › Letter Board](../../../Technical_Design/UI/_UI_Module.md#letter-board)

## Purpose

Shows the letters of the [E_Mailbox_Nexus](../../03_Entities/Props/Interactive/E_Mailbox_Nexus/E_Mailbox_Nexus.md), and beside them what the player has in the backpack, so that a player can compare a weapon with a letter and send it ([M_Letter_Flow](../../02_Systems/Orders/M_Letter_Flow.md)). It opens with a press at the mailbox; the game goes on behind it.

## Mockup

```
+-------------------------------------------------------------------------------------+
| Mailbox Nexus                                                        Reputation 74  |
+------------------------+---------------------------+--------------------------------+
| Letters                | Arcane Academy            | Backpack                       |
| +--------------------+ | "The enclosed             | [    ][    ][    ][    ]       |
| | Adventurers Guild  | | specification is not a    | [    ][    ][    ][    ]       |
| | Sword         03:15| | suggestion."              |                                |
| +--------------------+ |                           | Burning Verdant Ebony Wand     |
| | Arcane Academy     | | Wanted                    | Quality 81, Masterwork         |
| | Wand          05:40| | Wand                      | Base damage 18                 |
| +--------------------+ | At least Masterwork       | Burn (Element)                 |
| | City Garrison      | | With Burn                 |                                |
| | Sword    1/3  08:00| | Pays 325 gold, 22 rep.    |                                |
| +--------------------+ | Failure costs 20 rep.     | [Send]                         |
|                        | [Pin]                     |                                |
+------------------------+---------------------------+--------------------------------+
| Rejected: not good enough, at least Masterwork wanted. -20 reputation       [Close] |
+-------------------------------------------------------------------------------------+
```

Values in the mockup are illustrative.

## Elements

| Element | Type | Shows | Data source |
| --- | --- | --- | --- |
| `Reputation_Value` | Value, in the header | The team's reputation | [M_Currencies](../../02_Systems/Progression/M_Currencies.md) |
| `Letters_Panel` | Panel, on the left, with one `Letter_Widget` for each letter, the oldest first | The letters on the board | [M_Letter_Flow › On the Board](../../02_Systems/Orders/M_Letter_Flow.md#on-the-board) |
| `Letter_Widget` | Widget | The client in its colour, the weapon it wants, the time left, with several pieces how many have arrived: `1/3`, and a mark on the one that this player has pinned | [_Client_Roster](../../03_Entities/NPCs/Clients/_Client_Roster.md) |
| `Letter_Panel` | Panel, in the middle | The selected letter: the client, its text, every criterion in a line of its own, what it pays, and what a missed letter and a rejected weapon cost where they cost something | [M_Commission_Criteria](../../02_Systems/Orders/M_Commission_Criteria.md#the-criteria), [Orders](../../06_Balancing/Orders.md) |
| `Pin_Button` | Button, under the letter | Pins the selected letter to the HUD of this player, or takes it off again: `[F] Pin`, `[F] Unpin` | [UI_Pinned_Letter](../Hud/UI_Pinned_Letter.md) |
| `Backpack_Panel` | Panel, on the right, with one `Backpack_Slot` for each slot of the backpack | The stack in each slot, as in [UI_Backpack](UI_Backpack.md#elements). What is no weapon is dimmed | [M_Inventory_Player › The Backpack](../../02_Systems/Inventory/M_Inventory_Player.md#the-backpack) |
| `Details_Value` | Value, under the slots | The selected weapon: its name, Quality with its tier, and modifiers, as in [UI_Backpack](UI_Backpack.md#elements) | [M_Quality](../../02_Systems/Crafting/M_Quality.md), [UI_Weapon_Modifiers](../Widgets/UI_Weapon_Modifiers.md) |
| `Send_Button` | Button | Sends the selected weapon in answer to the selected letter | [M_Letter_Flow › Sending a Weapon](../../02_Systems/Orders/M_Letter_Flow.md#sending-a-weapon) |
| `Result_Value` | Value, at the bottom | What became of the weapon this player sent last: taken, paid, or rejected with the reason and what it cost. Empty when the board opens | [M_Letter_Flow](../../02_Systems/Orders/M_Letter_Flow.md#sending-a-weapon) |
| `Close_Button` | Button | Back to the game | |

## States

- **No letter:** the list says that none is there, and the middle is empty.
- **Selected letter and selected slot:** each marked, one at a time.
- **The selected letter is gone,** because it was fulfilled or missed: none is selected until the player picks another, and the middle is empty. So a press that was meant for it never answers another letter.
- **A letter that runs out** has its time marked, below the threshold of [Orders › UI Thresholds](../../06_Balancing/Orders.md#ui-thresholds).
- **`Send_Button` is off** while no letter or no weapon is selected, and after a weapon was rejected until another letter or another weapon is selected: the same weapon for the same letter would only cost reputation again. It never says whether the weapon fits: that is for the player to find out ([M_Letter_Flow › Sending a Weapon](../../02_Systems/Orders/M_Letter_Flow.md#sending-a-weapon)).
- **Everything that changes shows at once,** whoever changed it.

## Input & Navigation

- **It opens** on the letter that was selected last, or on the first one. While there is none it opens on the first weapon of the backpack, or on its first slot. The first weapon is the selected slot.
- **Selecting a letter:** a click, or moving to it with the keyboard or the gamepad.
- **Selecting a weapon:** a click, or moving to its slot.
- **Sending:** `Send_Button`, and nothing else. The submit button (`Enter`, South button) on a weapon goes on to it, so pressing it twice sends the weapon.
- **Pinning:** `Pin_Button`, or the options button (`F`, North button), from anywhere on the board.
- **Closing:** the back button and `Close_Button`. The board also closes by itself when the mailbox is out of reach.

## Feedback

- **A new letter, a payment, a rejection and a missed letter** are told to everybody by [UI_Messages](../Hud/UI_Messages.md), over this screen too.

## Used By

- [F01_Commissions](../../01_Features/F01_Commissions.md), [E_Mailbox_Nexus](../../03_Entities/Props/Interactive/E_Mailbox_Nexus/E_Mailbox_Nexus.md)

## Waits for Later Steps

- **Icons for the weapon and the Element, and the trim of each client:** with the art style of the interface.
- **Sounds and effects:** the hiss of the tube at a new letter, a beacon that calls for an SOS letter which runs out, a chime and golden motes at a payment, a dull thud and a red stamp at a rejection. With the art.
