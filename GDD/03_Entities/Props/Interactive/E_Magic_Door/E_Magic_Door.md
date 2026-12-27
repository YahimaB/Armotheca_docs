---
id: E_Magic_Door
type: entity
category: Props
status: Draft
---

# Magic Door

> **Roster:** [_Prop_List](../../_Prop_List.md) · **Technical:** [Door_Instances](../../../../../Technical_Design/Exploration/Door_Instances.md)

## Description & Role

A door in the workshop's Threshold of Portals that opens onto one realm. Doors are the resource lifeline of the shop and are **bought, not granted**.

## Behaviour & States

When the door changes state: [M_Door_Lifecycle](../../../../02_Systems/Exploration/M_Door_Lifecycle.md), [M_Door_Purchase](../../../../02_Systems/Exploration/M_Door_Purchase.md). How it looks:

| State | Look |
| --- | --- |
| Locked | Dark, names the tier of the technology tree it needs |
| For sale | Sealed, with a price plaque |
| Ready | Closed |
| Entry Open | An open portal |
| In Progress | A shimmering sealed surface with the names of the members inside |
| Cooldown | Closed, at rest |

## Stats

Realm, price and required tier: [Progression › Doors](../../../../06_Balancing/Progression.md#doors). Timings: [Exploration › Doors](../../../../06_Balancing/Exploration.md#doors).

## Mechanics

- [M_Realm_Instancing](../../../../02_Systems/Exploration/M_Realm_Instancing.md): opening creates a fresh realm.
- [M_Horde_Forecast](../../../../02_Systems/Exploration/M_Horde_Forecast.md): an owned door shows what its horde is hardened against and weak to.

## UI

- [UI_Interaction_Prompt](../../../../05_UI/Hud/UI_Interaction_Prompt.md): open, enter and the price plaque.
- [UI_Door_Forecast](../../../../05_UI/World/UI_Door_Forecast.md): the forecast.

## Art & Audio References

- Look: [L00_Props › Magic Door](../../../../../Art_Direction/02_Locations/L00_Workshop/L00_Props.md#magic-door).

## Appears In

- [L00_Workshop](../../../../04_Locations/L00_Workshop/L00_Workshop.md) (Threshold of Portals)
- [F03_Expeditions](../../../../01_Features/F03_Expeditions.md), [F05_Shop_Progression](../../../../01_Features/F05_Shop_Progression.md)
