---
id: E_Arcane_Flora
type: entity
category: Props
status: Draft
---

# Arcane Flora

> **Roster:** [_Prop_List](../../_Prop_List.md) · **Technical:** [Resource_Nodes](../../../../../Technical_Design/Exploration/Resource_Nodes.md)

## Description & Role

Arcane trees. Harvested with an axe. Each node type has a distinct silhouette and colour, readable from across the realm. Rare variants glow.

## Behaviour & States

Intact → struck (visible damage per hit) → broken (drops its yield). Rules: [M_Harvesting](../../../../02_Systems/Exploration/M_Harvesting.md).

## Stats

Hits and yield: [Exploration › Nodes](../../../../06_Balancing/Exploration.md#nodes).

## Outputs

Yields Bog Oak or Ironwood ([_Item_List › Materials](../../../Items/_Item_List.md#materials)). Used for: Hilts, wand and staff shafts.

## UI

[UI_Interaction_Prompt](../../../../05_UI/Hud/UI_Interaction_Prompt.md)

## Art & Audio References

- Look: [Realm Props › Resource Nodes](../../../../../Art_Direction/01_Shared/Realm_Props.md#resource-nodes), and each realm's Props doc for its trees.

## Appears In

- Node types: Bog Oak and Ironwood ([L01](../../../../04_Locations/L01_Verdant_Corruption/L01_Verdant_Corruption.md))
- [F03_Expeditions](../../../../01_Features/F03_Expeditions.md)
