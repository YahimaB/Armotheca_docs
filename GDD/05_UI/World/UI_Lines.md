---
id: UI_Lines
type: ui
category: World
status: Draft
---

# Lines

> **Flow:** [_UI_Flow](../_UI_Flow.md) · **Technical:** [_Transport_Module › The View](../../../Technical_Design/Transport/_Transport_Module.md#the-view)

## Purpose

Shows in the air which helper sends where, what is on its way, and which line stands still ([M_Material_Transport › Lines](../../02_Systems/Transport/M_Material_Transport.md#lines)). Everybody sees the lines; only the player who lays one sees the new one.

## Elements

| Element | Shows |
| --- | --- |
| A thread | A line, from its helper up to its height, straight across and down to its target |
| A wisp | The unit that a pixie has sent, on its way along the thread |
| A stream | The thread of a nixie, thicker and in the colour of what flows in it, while it pours |
| The thread of the new line | From the helper to what the player stands before, or to the player |
| The reach | A ring on the floor around the start of the new line: how far it can go |

## States

- **A line that runs or waits:** a faint thread.
- **A line that has stopped:** the colour for danger.
- **Laying a line:** the new thread is in the colour for "allowed" or "not allowed", as a place is while building ([UI_Placement_Preview](UI_Placement_Preview.md)). The prompt says why it is not ([UI_Interaction_Prompt](../Hud/UI_Interaction_Prompt.md)).

## Used By

- [M_Material_Transport](../../02_Systems/Transport/M_Material_Transport.md), [M_Helpers](../../02_Systems/Transport/M_Helpers.md)
