---
id: M_Workshop_Tiers
type: mechanic
system: Progression
status: Draft
---

# Workshop Tiers

> **System:** [_Progression_System](_Progression_System.md) · **Technical:** [_Progression_Module › Tier Assets](../../../Technical_Design/Progression/_Progression_Module.md#tier-assets)

## Summary

Three workshop tiers, each bought with gold once the reputation threshold is met.

## Rules

| Workshop Tier | Unlocked Capabilities |
|---|---|
| **Tier 1: Rustic Forge** | Basic Anvil, Basic Smelter, Guild commissions |
| **Tier 2: Arcane Atelier** | Woodworking Lathe, Arcane Extractor, Academy commissions |
| **Tier 3: Astral Armotheca** | Quenching Basins, **The Great Crucible** (Uber-Weapon), Apex Arena gates |

1. Upgrading costs gold and needs enough reputation ([M_Currencies](M_Currencies.md)).
2. Each tier also makes new doors available ([M_Door_Purchase](../Exploration/M_Door_Purchase.md)); which ones: [Progression › Doors](../../06_Balancing/Progression.md#doors).
3. Each upgrade physically expands the workshop: new rooms, more station slots, a larger Threshold of Portals ([L00_Workshop](../../04_Locations/L00_Workshop/L00_Workshop.md)).
4. The game signals when an upgrade becomes affordable: a HUD hint and a glow on the upgrade ledger in the workshop.

## Tunable Parameters

Values: [Progression › Workshop Tiers](../../06_Balancing/Progression.md#workshop-tiers)

## UI

- Upgrade ledger: [_UI_Flow › Built Without a Doc](../../05_UI/_UI_Flow.md#built-without-a-doc). The affordability hint is planned.

## Used By

- [F05_Shop_Progression](../../01_Features/F05_Shop_Progression.md), [F06_Uber_Weapon](../../01_Features/F06_Uber_Weapon.md)

## Open Questions

- Tier 1 lists no lathe or extractor, yet every sword needs a hilt and every wand/staff needs a shaft and a core — should Tier 1 include a basic carving bench, or sell starter hilts? (The Phase 1 roadmap already includes the lathe and extractor.)
- Quenching Basins unlock at Tier 3, but the Tier 1 blade pipeline ends with quenching — is the Tier 3 basin an upgrade of a basic one?
- At which tier do the Carving Bench, Purity Distiller and Assembly Bench unlock? The table above doesn't say.
- Are station placements fixed per tier, or can players rearrange the workshop (PlateUp!-style)?
