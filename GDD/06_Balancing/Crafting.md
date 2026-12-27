---
id: Crafting
type: balancing
system: Crafting
status: Draft
---

# Crafting Balancing

> **System:** [_Crafting_System](../02_Systems/Crafting/_Crafting_System.md)

Values marked `*` are initial values not yet validated by playtest.

## Quality Tiers

Owner: [M_Quality](../02_Systems/Crafting/M_Quality.md)

| Tier | Quality range | Notes |
| --- | --- | --- |
| Crude | 1–39 |  |
| Standard | 40–74 |  |
| Masterwork | 75–94 |  |
| Flawless | 95–100 |  |

## Assembly

Owner: [M_Assembly](../02_Systems/Crafting/M_Assembly.md)

| Parameter | Value | Notes |
| --- | --- | --- |
| Locking animation | 0.5 s |  |

## Payload Damage

Owner: [M_Assembly](../02_Systems/Crafting/M_Assembly.md)

How each payload is made: [M_Resource_Processing › Components](../02_Systems/Processing/M_Resource_Processing.md#components). A payload has no Element: that comes from a treatment ([M_Weapon_Modifiers](../02_Systems/Crafting/M_Weapon_Modifiers.md)).

| Payload | Stock | Tier | Base damage | Notes |
| --- | --- | --- | --- | --- |
| Blade | Iron Ingot | I | 20* |  |
| Blade | Cast Steel | III | 30* | Between the two cut blades of its tier, Obsidian and Brimstone |
| Blade | Star-steel | V | 42* | The value of the cut Star Metal blade |
| Blade | Layered Billet | VIII | 56* |  |
| Core | Verdant Essence | II | 18* |  |
| Core | Salamander Ichor | IV | 28* |  |
| Core | Void Slime Core | VIII | 34* |  |
| Core | Wraith Essence | VII | 36* |  |

Cut with the pipelines on 2026-12-27: blades of Obsidian 28*, Brimstone 32*, Quartz 36*, Glacial Ice-Ore 40* and Star Metal 42*. These raws go into other materials now.

## Foundation Timber

Owner: [M_Weapon_Modifiers](../02_Systems/Crafting/M_Weapon_Modifiers.md)

The timber of a Hilt or a shaft sets how many expeditions a treatment lasts, the same for an Element and an Action. A later timber holds it longer.

| Timber | Tier | Treatment life | Notes |
| --- | --- | --- | --- |
| Ironwood | I | 2 expeditions* |  |
| Ash Wood | III | 3 expeditions* | As long as a [forecast](Exploration.md#horde-forecast) holds |
| Ebony | V | 4 expeditions* |  |
| Willow | VII | 5 expeditions* |  |
