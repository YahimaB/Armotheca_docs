---
id: E_Mineral_Vein
type: entity
category: Props
status: Draft
---

# Mineral Vein

> **Roster:** [_Prop_List](../../_Prop_List.md) · **Technical:** [Resource_Nodes](../../../../../Technical_Design/Exploration/Resource_Nodes.md)

## Description & Role

Ore veins and crystal clusters. Harvested with a pickaxe. Each node type has a distinct silhouette and colour, readable from across the realm. Rare variants glow.

## Behaviour & States

Intact → struck (visible damage per hit, and part of its yield drops with the hits) → used up when its node inventory is empty. Rules: [M_Harvesting](../../../../02_Systems/Exploration/M_Harvesting.md).

## Stats

Hits and yield: [Exploration › Nodes](../../../../06_Balancing/Exploration.md#nodes).

## Outputs

Yields ores and crystals ([_Item_List › Materials](../../../Items/_Item_List.md#materials)). Used for: Blades (smelting).

## UI

[UI_Interaction_Prompt](../../../../05_UI/Hud/UI_Interaction_Prompt.md)

## Art & Audio References

- Look: [Realm Props › Resource Nodes](../../../../../Art_Direction/01_Shared/Realm_Props.md#resource-nodes), and each realm's Props doc for its veins.

## Appears In

- Node types: Iron Vein ([L01](../../../../04_Locations/L01_Verdant_Corruption/L01_Verdant_Corruption.md), L02 and L04), Obsidian and Brimstone ([L02](../../../../04_Locations/L02_Pyroclastic_Trench/L02_Pyroclastic_Trench.md)), Quartz and Star Metal ([L03](../../../../04_Locations/L03_Astral_Quarry/L03_Astral_Quarry.md)), Glacial Ice-Ore ([L04](../../../../04_Locations/L04_Frostbite_Cavern/L04_Frostbite_Cavern.md))
- [F03_Expeditions](../../../../01_Features/F03_Expeditions.md)
