---
id: E_Void_Merchant
type: entity
category: Props
status: Draft
---

# Void Merchant

> **Roster:** [_Prop_List](../../_Prop_List.md) · **Technical:** [_Progression_Module › The Merchant](../../../../../Technical_Design/Progression/_Progression_Module.md#the-merchant)

## Description & Role

A small travelling stall that stands in the workshop as if it had grown there overnight, with its silent owner behind the counter. It is where the team's gold becomes raws, and where what is missing right now may lie.

## Behaviour & States

- **It is one target with one use:** a press opens its window ([UI_Void_Merchant](../../../../05_UI/Screens/UI_Void_Merchant.md)).
- **It is always open,** and any number of players can look at the goods at once.
- **It stands beside the building floor** and cannot be moved.

Rules: [M_Void_Merchant](../../../../02_Systems/Progression/M_Void_Merchant.md).

## Mechanics

- [M_Void_Merchant](../../../../02_Systems/Progression/M_Void_Merchant.md): what is sold, and how.
- [M_Instant_Interaction](../../../../02_Systems/Interaction/M_Instant_Interaction.md): opening the window.

## UI

- [UI_Void_Merchant](../../../../05_UI/Screens/UI_Void_Merchant.md), [UI_Merchant_Marker](../../../../05_UI/World/UI_Merchant_Marker.md)

## Art & Audio References

- Look: [L00_Characters › Void Merchant](../../../../../Art_Direction/02_Locations/L00_Workshop/L00_Characters.md#void-merchant).

## Appears In

- [F05_Shop_Progression](../../../../01_Features/F05_Shop_Progression.md)

## Waits for Later Steps

- **Its place in the workshop** ([L00_Workshop](../../../../04_Locations/L00_Workshop/L00_Workshop.md)): with the doc of the location.
- **The sound of coins for a sale:** with the art. It has no voice.
