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

Intact → struck (visible damage per hit, and part of its yield drops with the hits) → used up when its node inventory is empty. Rules: [M_Harvesting](../../../../02_Systems/Exploration/M_Harvesting.md).

## Stats

Hits and yield: [Exploration › Nodes](../../../../06_Balancing/Exploration.md#nodes).

## Outputs

Yields one timber: Bog Oak, Ironwood, Ash Wood, Ebony or Willow. The trees of L01 also give Bark and Sap by chance ([_Item_List › Raw Materials](../../../Items/_Item_List.md#raw-materials)). Bog Oak is burned to Charcoal; the others become Hilts and shafts.

## UI

[UI_Interaction_Prompt](../../../../05_UI/Hud/UI_Interaction_Prompt.md)

## Art & Audio References

- Look: [Realm Props › Resource Nodes](../../../../../Art_Direction/01_Shared/Realm_Props.md#resource-nodes), and each realm's Props doc for its trees.

## Appears In

- Node types: Bog Oak and Ironwood ([L01](../../../../04_Locations/L01_Verdant_Corruption/L01_Verdant_Corruption.md)), Ash Wood ([L02](../../../../04_Locations/L02_Pyroclastic_Trench/L02_Pyroclastic_Trench.md)), Ebony ([L03](../../../../04_Locations/L03_Astral_Quarry/L03_Astral_Quarry.md)), Willow ([L04](../../../../04_Locations/L04_Frostbite_Cavern/L04_Frostbite_Cavern.md))
- [F03_Expeditions](../../../../01_Features/F03_Expeditions.md)
