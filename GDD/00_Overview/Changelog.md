---
id: Changelog
type: overview
status: Draft
---

# Changelog

> **Vision:** [Vision](Vision.md)

Newest first. Required when a rule or number changes in an `Approved` or `Implemented` doc.

- 2026-12-26 — [Style](../../Art_Direction/00_Basics/Style.md#2-target-look) — The target look is now soft stylised: clean surfaces on every tier, in physically based light. The tiers keep their thickness and bevel values and now set shape only. Artisans are about five and a half heads tall. Prompts are built as labelled sections ([Prompting §3](../../Art_Direction/00_Basics/Prompting.md#3-building-a-prompt)). The workshop's materials and the Player model were made for the previous look and need a pass.
- 2026-12-23 — [L00_Workshop](../04_Locations/L00_Workshop/L00_Workshop.md#layout) — Layout rewritten to the Anvil Island of the plan, which the white-block build already follows: the hall on a giant anvil, walls on the north and north-east only, the Mailbox Nexus on a post at the open south side, the tower built into the east corner on the heel, the Crucible Hall on the broken tip of the horn with no bridge, the forge-heart in the anvil's waist.
- 2026-12-23 — [Style](../../Art_Direction/00_Basics/Style.md#2-target-look) — The target look is now stylised realism, with three art tiers (World, Set, Hand). The look of entities and locations moved out of the GDD into `Art_Direction/`; entity docs link it from Art & Audio References, location docs from Mood & Lighting.
- 2026-12-15 — [M_Carry_Model](../02_Systems/Interaction/M_Carry_Model.md) — Four weapon slots (two swords, two wands) on keys 1–4 replace the one weapon slot and the Equip key; attacks use the weapon in the hands. The backpack grows to 24 slots for any item and opens as a screen. New: [M_Station_Building](../02_Systems/Processing/M_Station_Building.md), a building menu that only shows stations and costs for now.
- 2026-12-14 — [M_Void_Merchant](../02_Systems/Progression/M_Void_Merchant.md) — New mechanic: a stall in the workshop sells a few changing goods for gold.
- 2026-12-14 — [Vision](Vision.md#locked-constraints) — Locked constraint 3 changed from "no automation at launch" to "hands make quality, factories make quantity", because the workshop tiers gave too little depth. The [Void Factory prototype](../../Development_Phases/Prototype_Void_Factory.md) tests it first.
- 2026-12-13 — [UI_Pinned_Letter](../05_UI/Hud/UI_Pinned_Letter.md) — Pinning rules taken from the white-block build: one letter per player. Settled by the build: one shared reputation number without levels, and a prompt with one line for a press and one for a hold.
- 2026-12-13 — [_World_Map](../04_Locations/_World_Map.md) — Nodes per band and workshop rooms taken from the white-block build. Settled by the build: the Apex Arena gate opens at Tier 3 in every realm, mobs can chase players into the Entry, Iron Veins also appear in L02 and L04, upgrades open the East Wing and the Crucible Hall, each door has its own receiving basket.
- 2026-12-13 — [_Mob_Roster](../03_Entities/Mobs/_Mob_Roster.md#apex-guardians) — Phases and attacks of the four Apex Guardians and the new client [E_Celestial_Court](../03_Entities/NPCs/Clients/E_Celestial_Court/E_Celestial_Court.md), taken from the white-block build. Settled by the build: a Guardian stays gone once its catalyst stands on the pedestal, locked doors are visible, the lathe's output is chosen before turning, a Thorned Pelt becomes a hilt, the drop-chute needs a moment, no Guild bonus for Masterwork.
- 2026-12-13 — [M_Prestige](../02_Systems/Endgame/M_Prestige.md) — New mechanic that collects the Prestige rules. Mechanics settled by the build: realms end with their expedition, Realm Pressure is capped, carving has timed cuts, anyone collects loose drops, Drop has its own button, gold buys no stations, letters need no acceptance, batch orders are delivered one weapon at a time.
- 2026-12-13 — [Balancing](../06_Balancing/Combat.md) — Missing values added from the white-block build: mob speed, attacks, drops and groups, node yields, movement feel, client weights and demands, station times and mini-game zones. Conflicting letter lifespans, SOS gold and work times settled by the build.
- 2026-12-12 — [Balancing](../06_Balancing/Combat.md) — First values for mobs, Apex Guardians, payload damage, clients, carving, the ritual and Prestige, taken from the white-block build. All marked `*`.
- 2026-11-02 — [Vision](Vision.md) — GDD reorganised from zone folders (`Common/`, `Shop/`, `Exploration/`, `UI_Design/`) into the type layout. Content moved, no rules or values changed.
