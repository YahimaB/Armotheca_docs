---
id: F06_Uber_Weapon
type: feature
status: Draft
priority: Must
owner:
milestone: Phase 4
pillars: [Tangible Endgame Aspiration]
---

# The Uber-Weapon (Endgame)

> **Hub:** [_Feature_List](_Feature_List.md) · **Technical:** [_Module_Map › Features](../../Technical_Design/_Module_Map.md#features)

## Purpose

The Uber-Weapon — **The Primordial Armament** — is the legendary magnum opus of the Armotheca lineage and the campaign's win condition. It gives every commission and expedition a long-term purpose, and its forging is not a silent menu click but an intense, synchronised co-op event that calls on every craft the team has mastered.

## Player Experience

- **Climactic finale:** the final forge is a set-piece where every player has a role under pressure.
- **Long-term anticipation:** each catalyst brought home is a visible, celebrated step toward the end.
- **Mastery showcase:** the ritual repeats the workshop's kinds of manual work at higher intensity, on stations of its own, rewarding skills built over the campaign.

## References

- **Factorio (rocket launch):** a clear macro-objective that ends the campaign.
- **Subnautica (Neptune rocket):** a multi-phase construction project needing rare ingredients from the most dangerous places.
- **Overcooked (final level):** a frantic finale combining every mechanic learned.

## Mechanics

- [M_Forging_Ritual](../02_Systems/Endgame/M_Forging_Ritual.md)
- [M_Prestige](../02_Systems/Endgame/M_Prestige.md): playing on after the campaign.
- [M_Research](../02_Systems/Progression/M_Research.md#what-the-workshop-tiers-gated): complete tiers open the Apex Arenas; the first station of Tier VIII brings the Crucible Hall back.

## Entities

- [E_Primordial_Catalyst](../03_Entities/Items/Catalysts/E_Primordial_Catalyst/E_Primordial_Catalyst.md): the four ingredients.
- Apex Guardians that guard them: see [_Mob_Roster](../03_Entities/Mobs/_Mob_Roster.md).
- [E_Great_Crucible](../03_Entities/Props/Workstations/E_Great_Crucible/E_Great_Crucible.md) and the catalyst display pedestal ([_Prop_List › Gaps](../03_Entities/Props/_Prop_List.md#gaps)).

## Locations

- [L00_Workshop](../04_Locations/L00_Workshop/L00_Workshop.md): the ritual.
- Apex Arenas of every realm: see [_World_Map](../04_Locations/_World_Map.md).

## UI

- Ritual phase display and the campaign victory screen: [_UI_Flow › Built Without a Doc](../05_UI/_UI_Flow.md#built-without-a-doc).

## Scope

| Item | MVP | Stretch |
| --- | --- | --- |
| Catalysts, the 4-phase ritual and the victory screen | Yes | |
| Prestige Endless Mode ([M_Prestige](../02_Systems/Endgame/M_Prestige.md)) | Yes | |
| Unstable multi-door breaches in Prestige | | Not designed yet |
| Global high-score ladders | | Not designed yet |

Which phase delivers what: [Development Roadmap](../../Development_Phases/Development_Roadmap.md).

## Open Questions

- Does the Uber-Weapon obey the two-stat lock (Quality + Base Damage), or is it outside the normal weapon model?
- Can players wield the Uber-Weapon in Endless Mode?
