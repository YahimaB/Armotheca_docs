---
id: UI_Notice
type: ui
category: Popups
status: Draft
---

# Notice

> **Flow:** [_UI_Flow](../_UI_Flow.md) · **Technical:** [_UI_Module › Notice](../../../Technical_Design/UI/_UI_Module.md#notice)

## Purpose

One message over everything else that the player answers with a button. It tells why something ended, and it stands in front of a wait that can be cancelled.

## Elements

| Element | Type | Shows | Data source |
| --- | --- | --- | --- |
| `Message_Text` | Text | What happened, or what is waited for | Whoever shows the notice |
| `Confirm_Button` | Button | The one answer; its caption comes with the notice: "OK" for a reason, "Cancel" for a wait | |

## States

- **A wait:** hosting or joining is on its way; the button cancels it.
- **A reason:** hosting or joining failed, or the session ended without the player choosing it ([F07_Co_Op › The Session](../../01_Features/F07_Co_Op.md#the-session)).
- **One at a time:** a new notice takes the place of the one that is shown.

## Input & Navigation

- While a notice is shown, nothing under it takes input, and the back and pause buttons do nothing.
- Keyboard and gamepad start on `Confirm_Button`. When the notice closes, they return to the element they were on.

## Waits for Later Steps

- **A second button,** for a question whose answer cannot be undone: with the first such question, which is starting the workshop over.

## Used By

- [F07_Co_Op](../../01_Features/F07_Co_Op.md), [UI_Main_Menu](../Screens/UI_Main_Menu.md), [UI_Join](../Screens/UI_Join.md)
