---
id: L00_Workshop
type: location
unlock: Start of the game
status: Draft
---

# The Workshop (Armotheca Pocket Realm)

> **World:** [_World_Map](../_World_Map.md) · **Technical:** [_Progression_Module › Technical Specifications](../../../Technical_Design/Progression/_Progression_Module.md#technical-specifications)

## Purpose in Progression

The home base. Every session starts and ends here, and it grows with each workshop tier ([M_Workshop_Tiers](../../02_Systems/Progression/M_Workshop_Tiers.md)), up to a luminous Astral Forge suspended in starlight.

## Layout

The workshop stands on the Anvil Island: a giant blacksmith's anvil floating in the void, its long axis running from west to east. A six-sided hall stands on its flat top, a round tower on its heel in the east, and the Crucible Hall on the broken-off tip of its horn in the west. Measurements are in the [plan](../../../Art_Direction/02_Locations/L00_Workshop/L00_Plan.md); where this doc and the plan disagree, this doc wins.

![Plan](../../../Art_Direction/02_Locations/L00_Workshop/L00_Workshop_Plan.png)

| Room | Where | What stands there |
| --- | --- | --- |
| **Workshop Hall** | Centre, on the anvil's top | A regular hexagon with one flat side facing north and a stone pillar at five corners; the tower takes the east corner. Walls close the north and north-east sides; the south-east, south, south-west and north-west sides are open onto a strip of the anvil's top and the void beyond it. A glass dome on six ribs covers it, open in a ring above the centre. The [E_Assembly_Bench](../../03_Entities/Props/Workstations/E_Assembly_Bench/E_Assembly_Bench.md) stands on a crystal window in a rune ring under that opening; the metal stations stand on the east side, the wood and essence stations on the west side ([_Prop_List](../../03_Entities/Props/_Prop_List.md)). Also storage, the upgrade ledger, the catalyst pedestal, the Weapon Rack, the Void Bin and the Training Dummy ([_Prop_List › Gaps](../../03_Entities/Props/_Prop_List.md#gaps)). |
| **Threshold of Portals** | North wall | One [E_Magic_Door](../../03_Entities/Props/Interactive/E_Magic_Door/E_Magic_Door.md) per realm, each with a receiving basket beside it for what the [E_Aether_Chute](../../03_Entities/Props/Interactive/E_Aether_Chute/E_Aether_Chute.md) sends |
| **Mailbox Nexus** | A free-standing post in the middle of the open south side | [E_Mailbox_Nexus](../../03_Entities/Props/Interactive/E_Mailbox_Nexus/E_Mailbox_Nexus.md) |
| **Merchant's corner** | Open south-east side | [E_Void_Merchant](../../03_Entities/Props/Interactive/E_Void_Merchant/E_Void_Merchant.md) |
| **Tower of Void Rooms** (East Wing) | On the anvil's heel, built into the hall's east corner and sharing its floor: the north-east wall runs into it, and its wall is open towards the centre of the hall, with no door | Doors to void rooms ([Prototype: Void Factory](../../../Development_Phases/Prototype_Void_Factory.md#void-room)) round the inner wall on every level, with a flat walkway in front of them. The Rune Lift fills the open middle and is the only way between levels; there is no ramp and no stair. New levels are added on top. |
| **Crucible Hall** | On the tip of the anvil's horn, which grows out of the west corner of the anvil's top | [E_Great_Crucible](../../03_Entities/Props/Workstations/E_Great_Crucible/E_Great_Crucible.md) and the other stations of the ritual ([M_Forging_Ritual](../../02_Systems/Endgame/M_Forging_Ritual.md)) |
| **Underside** | Inside the anvil, below the hall | Scenery, not reachable: the anvil narrows into a waist circled by two forged rings and widens again into a base on four feet. The forge-heart, a molten core in a rune cage, burns in the waist; its light rises up a shaft to the crystal window under the Assembly Bench |

The Tower of Void Rooms and the Crucible Hall are closed until an upgrade opens them. Until its upgrade the horn is broken near its root: the tip floats apart across a gap, carrying the ruined Crucible Hall, nothing crosses the gap, and a rune edge closes the break. With the upgrade the tip drifts back and is joined on, and the top of the horn becomes the way to the Crucible Hall. The layout never requires jumping to reach a station, and no open side or edge lets a player fall off by accident.

## Player Flow

Read letters at the board → process and assemble at stations → dispatch at the Outgoing Tube; expedition players leave and return through the doors. Factory players carry raw resources from the portal baskets into the tower, ride the Rune Lift to a level, and watch or enter their void rooms through the doors.

## Props & Nodes

| Entity | Where | Notes |
| --- | --- | --- |
| [E_Assembly_Bench](../../03_Entities/Props/Workstations/E_Assembly_Bench/E_Assembly_Bench.md) | Hall centre, in the rune ring | Under the opening of the dome |
| [E_Smelting_Forge](../../03_Entities/Props/Workstations/E_Smelting_Forge/E_Smelting_Forge.md), [E_Anvil](../../03_Entities/Props/Workstations/E_Anvil/E_Anvil.md), [E_Quenching_Basin](../../03_Entities/Props/Workstations/E_Quenching_Basin/E_Quenching_Basin.md) | Hall, east side | Metal stations |
| [E_Woodworking_Lathe](../../03_Entities/Props/Workstations/E_Woodworking_Lathe/E_Woodworking_Lathe.md), [E_Carving_Bench](../../03_Entities/Props/Workstations/E_Carving_Bench/E_Carving_Bench.md), [E_Arcane_Extractor](../../03_Entities/Props/Workstations/E_Arcane_Extractor/E_Arcane_Extractor.md), [E_Purity_Distiller](../../03_Entities/Props/Workstations/E_Purity_Distiller/E_Purity_Distiller.md) | Hall, west side | Wood and essence stations |
| [E_Magic_Door](../../03_Entities/Props/Interactive/E_Magic_Door/E_Magic_Door.md) | North wall | One per realm |
| [E_Mailbox_Nexus](../../03_Entities/Props/Interactive/E_Mailbox_Nexus/E_Mailbox_Nexus.md) | Open south side | On a free-standing post |
| [E_Void_Merchant](../../03_Entities/Props/Interactive/E_Void_Merchant/E_Void_Merchant.md) | Open south-east side |  |
| [E_Great_Crucible](../../03_Entities/Props/Workstations/E_Great_Crucible/E_Great_Crucible.md) | Crucible Hall, at its centre |  |
| Rune Lift, void-room doors | Tower of Void Rooms | No doc yet: [_Prop_List › Gaps](../../03_Entities/Props/_Prop_List.md#gaps) |

## Mood & Lighting

An ancient sanctum of craft floating at the end of the universe, where magic is visibly at work: awe first, home second. A warm golden side and a cool violet side; the portals and the forge-heart are the brightest lights. Look, pictures and prompts: [L00_Scene](../../../Art_Direction/02_Locations/L00_Workshop/L00_Scene.md); target look: [Style §2](../../../Art_Direction/00_Basics/Style.md#2-target-look).

## Connections

- **Realms:** through the Magic Doors on the north wall ([_World_Map](../_World_Map.md)).
- **Void rooms:** through their doors in the Tower of Void Rooms ([Prototype: Void Factory](../../../Development_Phases/Prototype_Void_Factory.md)).
- **Crucible Hall:** along the horn from the hall's west corner, once its upgrade has joined the broken tip back on.

## UI

- [UI_Letter_Commission_Board](../../05_UI/World/UI_Letter_Commission_Board.md), [UI_Assembly_Bench](../../05_UI/World/UI_Assembly_Bench.md), [UI_Void_Merchant](../../05_UI/Screens/UI_Void_Merchant.md)

## Open Questions

- [M_Workshop_Tiers](../../02_Systems/Progression/M_Workshop_Tiers.md) gives the East Wing "more storage" at Tier 2. Now that the East Wing is the Tower of Void Rooms, where does that storage go?
- How long the Rune Lift waits after it is left empty before it fades, and what happens when players on two levels call it at once.
- The tower's wall is open towards the hall with no door: what closes the tower before its upgrade?
- What the players see and do while the horn's tip drifts back at its upgrade; the reconstruction moment is not designed yet ([Implementation_Status](../../../Development_Phases/Implementation_Status.md#where-the-build-differs-from-the-docs)).
