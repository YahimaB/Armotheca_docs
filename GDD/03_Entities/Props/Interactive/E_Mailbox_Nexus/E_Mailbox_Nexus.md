---
id: E_Mailbox_Nexus
type: entity
category: Props
status: Draft
---

# Mailbox Nexus

> **Roster:** [_Prop_List](../../_Prop_List.md) · **Technical:** [_Orders_Module › The Mailbox](../../../../../Technical_Design/Orders/_Orders_Module.md#the-mailbox)

## Description & Role

A magical pneumatic tube where letters from factions across the planes arrive, with the letter board beside it. Finished weapons leave the workshop through the same tube. It is the commercial hub of the workshop, and there is one.

## Behaviour & States

- **It is one target with one use:** a press reads the board. Letters are read there and weapons are sent from there ([UI_Letter_Commission_Board](../../../../05_UI/Screens/UI_Letter_Commission_Board.md)), so there is no second place to go to with a weapon.
- **Any number of players can read it at once,** and each picks for themself.
- **It holds nothing.** A weapon goes from the backpack straight to the client.

Rules: [M_Letter_Flow](../../../../02_Systems/Orders/M_Letter_Flow.md).

## Mechanics

- [M_Letter_Flow](../../../../02_Systems/Orders/M_Letter_Flow.md): what arrives here and what is sent.
- [M_Instant_Interaction](../../../../02_Systems/Interaction/M_Instant_Interaction.md): reading the board.

## UI

- [UI_Letter_Commission_Board](../../../../05_UI/Screens/UI_Letter_Commission_Board.md), [UI_Mailbox_Marker](../../../../05_UI/World/UI_Mailbox_Marker.md)

## Art & Audio References

- Look: [L00_Props › Mailbox Nexus](../../../../../Art_Direction/02_Locations/L00_Workshop/L00_Props.md#mailbox-nexus).

## Appears In

- [F01_Commissions](../../../../01_Features/F01_Commissions.md)

## Waits for Later Steps

- **Its place in the workshop** ([L00_Workshop](../../../../04_Locations/L00_Workshop/L00_Workshop.md)): with the doc of the location.
- **How a letter drops out of the tube and a weapon flies into it:** with the art.
