---
id: F03_Expeditions
type: feature
status: Draft
priority: Must
owner:
milestone: Phase 1
pillars: [Dimensional Contract Cycle]
---

# Expeditions (Magic Doors, Realms & Gathering)

> **Hub:** [_Feature_List](_Feature_List.md) · **Technical:** [_Module_Map › Features](../../Technical_Design/_Module_Map.md#features)

## Purpose

Magic Doors are the resource lifeline of *Armotheca*. Each door opens onto a compact, hand-crafted pocket realm with its own look, resources and monsters. Buying a door is a deliberate investment ([M_Door_Purchase](../02_Systems/Exploration/M_Door_Purchase.md)), going in is a commitment ([M_Door_Lifecycle](../02_Systems/Exploration/M_Door_Lifecycle.md)), and coming home is the team's own decision, pushed by pressure instead of a countdown ([_Exploration_System](../02_Systems/Exploration/_Exploration_System.md)). Resources are the reason to go through, and they lie somewhere else every time, so teams scout and split up instead of running a memorised route. Inside, a realm is seen from high above ([M_Realm_Camera](../02_Systems/Exploration/M_Realm_Camera.md)) and a horde closes in from every side ([M_Mob_Spawning](../02_Systems/Exploration/M_Mob_Spawning.md)): the question of every expedition is how much the team can take before the horde is too large.

## Player Experience

- **Investing in reach:** buying a new door is a visible milestone and a real choice of where to spend gold.
- **Reading the door:** the forecast on a door says which treatments its horde shrugs off and which it fears, so the team re-treats its weapons before it goes in.
- **Something to hold:** a planted rig keeps sending raws home for as long as the team keeps the horde off it.
- **Targeted expeditions:** teams pick a door and a band based on active letters (*"We need a Frost Core and Iron Ore — open the Frostbite Cavern!"*).
- **Instant identity:** one glance through a door tells players which realm it is and what it offers.
- **Fresh but learnable:** the layout is familiar enough to plan a route; resources and mobs move every opening.
- **Commit to the dive:** once the entry window closes, the team inside is the team that has to make it work.
- **Self-paced return:** pressure comes from the core loop (deadlines, capacity, rising danger), not a countdown.
- **A horde that never stops:** waves arrive around every player from the first minute and grow with Realm Pressure, so a realm is never safe and never quiet.
- **Harvest under siege:** striking a node means standing still while the horde closes in; the harvester's own weapons and their teammates buy the seconds it takes.
- **Escalating danger and room for big fights:** deeper areas hold better materials and stronger mobs; Apex Guardian fights fit in a normal expedition.
- **Readable, satisfying harvesting:** distinct node silhouettes, and every strike has a crunch, a chip effect and visible damage.
- **Meaningful capacity:** backpack space is limited; the Aether Chute and teammates relieve the pressure.

## References

- **Lethal Company:** short extraction runs where greed versus safety drives leaving; small known maps with randomised loot; limited carry capacity.
- **Deep Rock Galactic:** escalating swarms while the team mines; biomes that change both resources and threats.
- **Deep Rock Galactic: Survivor:** mining a vein while the horde closes in; a high camera that shows the swarm on every side.
- **Vampire Survivors:** waves that arrive from off screen and grow with time, until leaving is the only answer.
- **Moonlighter:** a gate between the safe shop and the dangerous dungeon, crossed many times per day; themed dungeons with distinct material pools.
- **Valheim:** readable resource nodes with satisfying per-hit feedback.

## Mechanics

- [M_Door_Purchase](../02_Systems/Exploration/M_Door_Purchase.md), [M_Door_Lifecycle](../02_Systems/Exploration/M_Door_Lifecycle.md), [M_Realm_Instancing](../02_Systems/Exploration/M_Realm_Instancing.md)
- [M_Harvesting](../02_Systems/Exploration/M_Harvesting.md), [M_Node_Spawning](../02_Systems/Exploration/M_Node_Spawning.md)
- [M_Mob_Spawning](../02_Systems/Exploration/M_Mob_Spawning.md), [M_Realm_Pressure](../02_Systems/Exploration/M_Realm_Pressure.md), [M_Realm_Camera](../02_Systems/Exploration/M_Realm_Camera.md)
- [M_Horde_Forecast](../02_Systems/Exploration/M_Horde_Forecast.md): what a door says about its horde.
- [M_Harvest_Rigs](../02_Systems/Exploration/M_Harvest_Rigs.md): rigs that send raws home.
- [M_Inventory_Player](../02_Systems/Inventory/M_Inventory_Player.md): backpack capacity.
- [M_Inventory](../02_Systems/Inventory/M_Inventory.md): drops lie on the floor of a realm, in its scene inventory, until somebody takes them.
- [M_Continuous_Interaction](../02_Systems/Interaction/M_Continuous_Interaction.md): harvesting. [M_Instant_Interaction](../02_Systems/Interaction/M_Instant_Interaction.md): doors and portals.
- Traversal: [M_Walk](../02_Systems/Movement/M_Walk.md), [M_Sprint](../02_Systems/Movement/M_Sprint.md), [M_Jump](../02_Systems/Movement/M_Jump.md).
- [M_Targeting](../02_Systems/Interaction/M_Targeting.md): harvest, door and portal prompts.

## Entities

- [E_Magic_Door](../03_Entities/Props/Interactive/E_Magic_Door/E_Magic_Door.md), [E_Exit_Portal](../03_Entities/Props/Interactive/E_Exit_Portal/E_Exit_Portal.md), [E_Aether_Chute](../03_Entities/Props/Interactive/E_Aether_Chute/E_Aether_Chute.md)
- [E_Mineral_Vein](../03_Entities/Props/Resource_Nodes/E_Mineral_Vein/E_Mineral_Vein.md), [E_Arcane_Flora](../03_Entities/Props/Resource_Nodes/E_Arcane_Flora/E_Arcane_Flora.md)
- [_Mob_Roster](../03_Entities/Mobs/_Mob_Roster.md)

## Locations

- [_World_Map](../04_Locations/_World_Map.md): realm directory and shared band structure.
- [L01_Verdant_Corruption](../04_Locations/L01_Verdant_Corruption/L01_Verdant_Corruption.md), [L02_Pyroclastic_Trench](../04_Locations/L02_Pyroclastic_Trench/L02_Pyroclastic_Trench.md), [L03_Astral_Quarry](../04_Locations/L03_Astral_Quarry/L03_Astral_Quarry.md), [L04_Frostbite_Cavern](../04_Locations/L04_Frostbite_Cavern/L04_Frostbite_Cavern.md)

## UI

- [UI_Realm_Pressure](../05_UI/Hud/UI_Realm_Pressure.md): rising danger without a countdown.
- [UI_Interaction_Prompt](../05_UI/Hud/UI_Interaction_Prompt.md): harvest prompts and door plaques.
- [UI_Door_Forecast](../05_UI/World/UI_Door_Forecast.md): what the horde is hardened against and weak to. [UI_Rig_State](../05_UI/World/UI_Rig_State.md): how a planted rig fares.

## Scope

| Item | MVP | Stretch |
| --- | --- | --- |
| First door (Verdant Corruption) | Yes | |
| Entry window and Realm Pressure | Yes | |
| Horde waves and the realm camera | Yes | |
| All four realms | Yes | |
| Horde forecast and harvest rigs | Yes | |

Which phase delivers what: [Development Roadmap](../../Development_Phases/Development_Roadmap.md).
