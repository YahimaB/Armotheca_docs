# Armotheca - Development Roadmap & Production Phases

> Design: [Vision](../GDD/00_Overview/Vision.md) · Tech: [Technical Overview](../Technical_Design/Technical_Overview.md) · Weekly plan: [Phase 1](Phase_1_Core_Loop.md) · Prototype: [Void Factory](Prototype_Void_Factory.md) · Current work: [Build Plan: Factory, Then Combat](Build_Plan_Factory_And_Combat.md) · Build: [Implementation Status](Implementation_Status.md)

Four phases that prove the core loop and the netcode first, then scale content toward the Uber-Weapon. The [Void Factory prototype](Prototype_Void_Factory.md) runs beside them: factories enter a phase only after its playtest gate.

**Current work on this branch (since 2026-12-30):** the game and its docs are rebuilt one system at a time ([Rebuild Plan](Rebuild_Plan.md)). What follows describes `master`.

**Work on `master` (since 2026-12-28):** the white-block build is ahead of the phases and behind the design. [Build Plan: Factory, Then Combat](Build_Plan_Factory_And_Combat.md) brings the technology tree and the horde into it. By decision of the user factories are part of the design now; the prototype's playtest questions stay open and are asked again after that plan.

**Contents:** [Networking-First Principle](#networking-first-principle) · [Phase 1](#phase-1-core-loop--workshop-prototype) · [Phase 2](#phase-2-co-op-hardening--customer-archetypes) · [Phase 3](#phase-3-realms-expanded-roster--progression) · [Phase 4](#phase-4-the-uber-weapon-ritual-polish--launch)

---

## Networking-First Principle

Adding networking to finished single-player code is harder and more expensive than building it networked from the start, so **every feature in every phase is developed and accepted as networked from its first version**. There is no separate "make it multiplayer" phase.

- **One code path:** Single-player is a PurrNet host with no clients. No feature has a single-player-only implementation.
- **How a feature is networked:** [Technical Overview §3](../Technical_Design/Technical_Overview.md#3-architecture-principles) and [Network_Architecture](../Technical_Design/Architectures/Network_Architecture.md).
- **Definition of Done for every feature:**
  - Works with host + at least 1 client (Multiplayer Play Mode / ParrelSync).
  - A late-joining client sees the correct current state.
  - A client disconnecting mid-action leaves no stuck state (locks, sockets, held items).
  - Bandwidth cost is noted when it adds per-tick traffic.
- **Phases 2–4 extend and harden** the network layer (drop-in/out, scale, latency resilience) instead of retrofitting it.

---

## Phase 1: Core Loop & Workshop Prototype
**Duration:** Months 1–3 (13 weeks)
**Focus:** Proving the common mechanics, physical crafting and 2-piece assembly in networked co-op from the first week.

Weeks, required sources and acceptance checks: [Phase 1 Weekly Plan](Phase_1_Core_Loop.md).

### Deliverables:
0. **Networking Foundation (Weeks 1–3):** hosting and joining through a Steam lobby, disconnect and rejoin, networked player movement, and the [networking spike](Phase_1_Core_Loop.md#spike-checklist) as a go/no-go gate before gameplay work.
1. **Common Mechanics:** [Movement](../GDD/02_Systems/Movement/_Movement_System.md), [Interaction](../GDD/02_Systems/Interaction/_Interaction_System.md) and [Combat](../GDD/02_Systems/Combat/_Combat_System.md).
2. **2-Piece Modular Assembly:** the assembly bench for swords, wands and staves ([Crafting](../GDD/02_Systems/Crafting/_Crafting_System.md)), with its hologram preview.
3. **Manual Processing Workstations:** the blade, foundation and core pipelines ([Processing](../GDD/02_Systems/Processing/_Processing_System.md)). The design replaced the pipelines with the stations of the technology tree on 2026-12-27; which of them Phase 1 delivers is to be planned.
4. **First Magic Door (Verdant Corruption):**
   - 1 single test realm (may be pre-loaded for the prototype).
   - The door's [lifecycle](../GDD/02_Systems/Exploration/M_Door_Lifecycle.md): entry window, expedition membership, member re-entry, Exit Portal.
   - 2 harvestable node types (Bog Oak, Iron Vein).
   - 1 hostile creature type (Bramble Stalker).
5. **Basic Letter Mailbox:** standard Adventurers Guild letters with verification of delivered items, the Letter Commission Board and pinned letters.

### Success Criteria:
- A team can take a letter, step into a door, chop wood, mine ore, kill 1 mob, return to the shop, smelt a blade, carve a hilt, assemble a sword, and deliver it for gold in under 5 minutes — in a 2-player Steam session, with a 4-player session completing the same loop without desync.

---

## Phase 2: Co-op Hardening & Customer Archetypes
**Duration:** Months 4–6
**Focus:** Making the Phase 1 co-op robust for 2–4 players, and full commission mechanics.

### Deliverables:
1. **Co-op Hardening:**
   - Drop-in / drop-out mid-session with full late-join state for every system (workshop, open realms, letters, treasury).
   - Polished Steam lobby flow: invites, join-in-progress, reconnect after a dropped connection.
   - Several realms open at once with players split between the workshop and different realms.
   - Latency resilience: playtests under simulated 150 ms / packet loss; decide whether combat needs prediction or lag compensation ([Technical Overview §5](../Technical_Design/Technical_Overview.md#5-open-technical-decisions)).
   - Bandwidth and desync audit with 4 players across all Phase 1 and Phase 2 systems.
2. **Customer Archetype Engine:**
   - All 5 archetypes of [_Client_Roster](../GDD/03_Entities/NPCs/Clients/_Client_Roster.md).
   - Expiration timers, dynamic reputation changes, and failure penalties.
3. **Realm Pressure & Drop-Chute:**
   - [Realm Pressure](../GDD/02_Systems/Exploration/M_Realm_Pressure.md) as the force that ends expeditions.
   - Aether Drop-Chute for remote item transfer from realms.

### Success Criteria:
- 4 players can play in a session: 2 diving into a door while 2 remain in the workshop, communicating and delivering orders seamlessly without desync.

---

## Phase 3: Realms, Expanded Roster & Progression
**Duration:** Months 7–10
**Focus:** Content scaling, all 4 realms, and shop tier progression.

### Deliverables:
1. **Full Realm Suite:** the 4 realms of [_World_Map](../GDD/04_Locations/_World_Map.md) with their materials and mobs, and per-opening spawning with letter guarantees.
2. **Apex Creature Encounters:** a unique Apex Guardian in each realm guarding one of the 4 Primordial Catalysts.
3. **Workshop Tier Evolution:**
   - The three tiers of [M_Workshop_Tiers](../GDD/02_Systems/Progression/M_Workshop_Tiers.md), with visual shop expansions, new rooms and more storage. The design cut the workshop tiers on 2026-12-27 for the technology tree of [M_Research](../GDD/02_Systems/Progression/M_Research.md); this deliverable and its milestone are to be planned again.
   - [Magic Door purchases](../GDD/02_Systems/Exploration/M_Door_Purchase.md) at the Threshold of Portals.
4. **Economy & Reputation Balancing:** tuning gold sinks, upgrade costs, and commission pricing curves.

### Success Criteria:
- Players can progress through Tier 1 to Tier 3 over multiple game sessions, defeating Apex Guardians and stocking rare catalysts.

---

## Phase 4: The Uber-Weapon Ritual, Polish & Launch
**Duration:** Months 11–13
**Focus:** Endgame climax, accessibility, audio-visual polish, and QA.

### Deliverables:
1. **The Grand Crucible (Uber-Weapon Ritual):**
   - The [forging ritual](../GDD/02_Systems/Endgame/M_Forging_Ritual.md), requiring full team coordination.
   - Campaign victory cinematic, stat recap, and transition to Endless Prestige Mode.
2. **Audio & Visual Polish:**
   - Soundscapes for all realms, tactile forging SFX, and adaptive music system.
   - Particle effects for elemental materials and Flawless glow.
3. **Accessibility & Quality of Life:** full gamepad remapping, colorblind options for element icons, an option to skip mini-games.
4. **Steam Deck & Performance Optimization:** the targets of [Technical Overview §2](../Technical_Design/Technical_Overview.md#2-target-specifications).

The engine is not upgraded during this phase ([Technical Overview §4](../Technical_Design/Technical_Overview.md#4-engine-upgrade-plan)).

### Success Criteria:
- Complete end-to-end campaign playthrough from opening the shop to forging the Uber-Weapon with zero critical blockers.
