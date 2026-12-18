---
id: E_Void_Merchant
type: entity
category: Props
status: Draft
---

# Void Merchant

> **Roster:** [_Prop_List](../../_Prop_List.md) · **Technical:** [_Market_Module › Technical Specifications](../../../../../Technical_Design/Market/_Market_Module.md#technical-specifications)

## Description & Role

A small travelling stall that stands in the workshop as if it had grown there overnight, with its silent owner behind the counter. It turns gold into time: what the team lacks right now may lie here.

## Behaviour & States

| State | Enters when | Does | Exits when |
| --- | --- | --- | --- |
| Open | Always | Shows its goods and counts down | Never |
| Delivery | The time is up | Replaces all goods | At once |

Rules: [M_Void_Merchant](../../../../02_Systems/Progression/M_Void_Merchant.md).

## Mechanics

- [M_Void_Merchant](../../../../02_Systems/Progression/M_Void_Merchant.md): selling.
- [M_Instant_Interaction](../../../../02_Systems/Interaction/M_Instant_Interaction.md): opening the screen, picking bought parts up from the counter.

## UI

- [UI_Void_Merchant](../../../../05_UI/Screens/UI_Void_Merchant.md), and a sign above the stall with the time until new goods come.

## Art & Audio References

- Look: an old crooked oak cart under a canopy of night sky, an hourglass on the counter, a tall stooped figure with three pale golden eyes. Prompt: [The Workshop › The Void Merchant's Stall](../../../../../Guidelines/Art_Direction/04_Locations/L00_Workshop/L00_Workshop_Prompts.md#04-the-void-merchants-stall).
- Sound: coins for a sale; no voice.

## Appears In

- [L00_Workshop](../../../../04_Locations/L00_Workshop/L00_Workshop.md)
- [F05_Shop_Progression](../../../../01_Features/F05_Shop_Progression.md)
