---
id: E_Purity_Distiller
type: entity
category: Props
status: Cut
---

# Purity Distiller

> **Roster:** [_Prop_List](../../_Prop_List.md) · **Technical:** [_Processing_Module › Technical Specifications](../../../../../Technical_Design/Processing/_Processing_Module.md#technical-specifications)

**Cut on 2026-12-27.** The stations of the technology tree replace it ([_Prop_List › Stations of the Technology Tree](../../_Prop_List.md#stations-of-the-technology-tree)); the closest is the Essence Alembic, with the Moon Stand for purifying. The doc is kept for the white-block build, which still has this station ([Implementation Status](../../../../../Development_Phases/Implementation_Status.md)).

## Description & Role

Distils an extract with flame valves until it crystallises.

## Behaviour & States

- **Input → output:** Extract → Core
- Unlock tier: [M_Workshop_Tiers](../../../../02_Systems/Progression/M_Workshop_Tiers.md).

## Mechanics

- [M_Resource_Processing](../../../../02_Systems/Processing/M_Resource_Processing.md): heat regulation and crystallisation.
- [M_Processing_Mini_Game](../../../../02_Systems/Processing/M_Processing_Mini_Game.md): keeping the temperature in its zone.

## UI

- [UI_Interaction_Prompt](../../../../05_UI/Hud/UI_Interaction_Prompt.md)
- Timing bar and gauge: [_UI_Flow › Built Without a Doc](../../../../05_UI/_UI_Flow.md#built-without-a-doc).

## Art & Audio References

- Look: [L00_Props › Workstations](../../../../../Art_Direction/02_Locations/L00_Workshop/L00_Props.md#workstations).

## Appears In

- [L00_Workshop](../../../../04_Locations/L00_Workshop/L00_Workshop.md)
- [F02_Weapon_Crafting](../../../../01_Features/F02_Weapon_Crafting.md)
