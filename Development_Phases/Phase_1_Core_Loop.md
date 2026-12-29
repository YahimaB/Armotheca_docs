# Phase 1: Core Loop & Workshop Prototype — Weekly Plan

> Part of the [Development Roadmap](Development_Roadmap.md) · Design: [Vision](../GDD/00_Overview/Vision.md) · Tech: [Technical Overview](../Technical_Design/Technical_Overview.md) · Naming: [Assets Naming](../Guidelines/Assets_Naming.md) · Art specs: [Modeling Guidelines](../Guidelines/Modeling_Guidelines.md)

**Duration:** 13 weeks (Months 1–3)
**Focus:** Prove the common mechanics, physical crafting and 2-piece assembly in networked co-op from the first week.

**Contents:** [Overview](#overview) · [Week 1](#week-1--project--network-foundation) · [Week 2](#week-2--networked-player--movement) · [Week 3](#week-3--steam-lobby--networking-spike-go--no-go-gate) · [Week 4](#week-4--interaction--carry-model) · [Week 5](#week-5--continuous-interactions-station-framework--workshop-greybox) · [Week 6](#week-6--blade-pipeline-smelting-forge-anvil-quenching-basin) · [Week 7](#week-7--foundation--core-pipelines-lathe-carving-bench-extractor-distiller) · [Week 8](#week-8--assembly-bench--weapons) · [Week 9](#week-9--mailbox-letters--gold) · [Week 10](#week-10--combat-player-side-health-downed--revive) · [Week 11](#week-11--magic-door-verdant-realm--resource-nodes) · [Week 12](#week-12--bramble-stalker) · [Week 13](#week-13--integration-playtest--performance)

---

> **Behind the design since 2026-12-27.** The weeks below plan the three processing pipelines, payload Elements, four weapon slots and workshop tiers. The design replaced them with the technology tree ([M_Research](../GDD/02_Systems/Progression/M_Research.md)), its stations ([M_Resource_Processing](../GDD/02_Systems/Processing/M_Resource_Processing.md)), weapon modifiers ([M_Weapon_Modifiers](../GDD/02_Systems/Crafting/M_Weapon_Modifiers.md)) and two weapon slots ([M_Inventory_Player](../GDD/02_Systems/Inventory/M_Inventory_Player.md)). The plan is not reworked; the work goes on in [Build Plan: Factory, Then Combat](Build_Plan_Factory_And_Combat.md).

## Phase Goal

The success criteria of [Phase 1 in the roadmap](Development_Roadmap.md#phase-1-core-loop--workshop-prototype).

## How to Read This Plan

Each week lists:
1. **Required sources** — the specs the week implements, then what must be delivered to the implementer **before the week starts** (models, textures, animations, audio, data values, decisions, accounts). Items marked *placeholder OK* can be replaced by greybox primitives, Unity built-in shapes or free stand-ins; the final asset can be swapped in later without code changes, as long as it keeps the names, pivots and sockets defined in the Modeling Guidelines.
2. **Work this week** — what gets built.
3. **Networking** — where the week's authority and replication are specified, and what only this week needs.
4. **Done when** — the acceptance check at the end of the week.

Final polygon and rig budgets: [Modeling Guidelines §4](../Guidelines/Modeling_Guidelines.md#4-polygon-and-rig-budgets).

### Global Definition of Done (every week)
- The [Definition of Done](Development_Roadmap.md#networking-first-principle) of the roadmap.
- Domain rules are plain C# with EditMode tests.

### Overview

| Week | Theme | Main Output |
|---|---|---|
| 1 | Project & network foundation | Unity project, folder/asmdef structure, host/join locally |
| 2 | Networked player & movement | Walk, sprint, jump, roll for every connected player |
| 3 | Steam lobby & networking spike | Join through Steam, RTT/bandwidth measured — **go/no-go gate** |
| 4 | Interaction & carry model | Pick up, drop, place, take, hand over; hands / weapon slot / backpack |
| 5 | Continuous interactions & workshop greybox | Hold-to-work with helpers, station framework, workshop layout |
| 6 | Blade pipeline | Smelting Forge, Anvil mini-game, Quenching Basin |
| 7 | Foundation & core pipelines | Lathe + Carving Bench, Arcane Extractor + Distiller |
| 8 | Assembly bench & weapons | 2-piece assembly, weapon naming, equip |
| 9 | Mailbox & letters | Guild letters, board, dispatch, verification, gold |
| 10 | Combat (player side) | Sword chain, magic orb, health, downed, revive |
| 11 | Magic Door & Verdant realm | Door lifecycle, realm loading, Exit Portal, node spawning & harvesting |
| 12 | Bramble Stalker | Networked mob AI, damage, drops, letter guarantee |
| 13 | Integration, playtest & performance | Full 5-minute loop, 4-player test, budget check, buffer |

---

## Week 1 — Project & Network Foundation

**Goal:** A clean Unity project where two instances can host and join a PurrNet session on the same machine.

### Required sources

Specs: [Assets Naming §3](../Guidelines/Assets_Naming.md#3-assets-folder-structure) · [_Networking_Module › Setup](../Technical_Design/Networking/_Networking_Module.md#setup) · [Application_Architecture §1](../Technical_Design/Architectures/Application_Architecture.md#1-scene-topology) · [_Core_Module](../Technical_Design/Core/_Core_Module.md#shared-types)

| Source | Type | Notes |
|---|---|---|
| Git repository with **Git LFS** enabled | Infrastructure | LFS tracking per Assets Naming §3. |
| Pinned versions: Unity 6.3 LTS patch, PurrNet (stable tag), Steamworks.NET | Decision | Exact versions for the manifest. PurrNet is already pinned. |
| Steam client installed | Account | Steam's test App ID is used until Armotheca has its own. |

### Work this week
- Create the project with URP; set up the `Assets/_Project/` folder structure, one `.asmdef` per namespace and `Tests/EditMode` + `Tests/PlayMode`.
- Install Steamworks.NET; create `PF_Network_NetworkManager` (in `Prefabs/Network/`) with the network rules and tick rate of the specs.
- Scenes: `Boot` → `MainMenu` (Host / Join buttons, placeholder uGUI) → `Workshop` (empty plane).
- Make the transport switchable from a `Settings_Network` asset.
- Set up local multiplayer testing (Unity Multiplayer Play Mode or ParrelSync).
- `Armotheca.Core` shared types (`ElementType`, `DropEntry`, `DropRoller`) with tests.

### Networking
- Host, client join and clean shutdown; `Workshop` loads for all players.

### Done when
- Two editor instances: one hosts, the other joins, both load `Workshop`; closing the host returns the client to `MainMenu`.

---

## Week 2 — Networked Player & Movement

**Goal:** Every connected player has a character with the full move set, seen correctly by everyone.

### Required sources

Specs: [_Movement_System](../GDD/02_Systems/Movement/_Movement_System.md) · [_Movement_Module](../Technical_Design/Movement/_Movement_Module.md) · [Movement balancing](../GDD/06_Balancing/Movement.md)

| Source | Type | Notes |
|---|---|---|
| `SK_Character_<Name>` player mesh, Humanoid rig | Skeletal mesh | *Placeholder OK* (capsule or a free Humanoid such as Unity's starter character). |
| Locomotion clips: `A_Player_Idle`, `A_Player_Walk`, `A_Player_Sprint`, `A_Player_JumpStart`, `A_Player_JumpLoop`, `A_Player_Land`, `A_Player_Roll` | Animations | *Placeholder OK* (free Humanoid clips, e.g. Mixamo). |
| 4 distinct player tint colors | Decision | So players are distinguishable before final characters exist. |
| Camera reference: distance, height, angle, follow behaviour | Decision | Third person; affects art budgets (Modeling Guidelines §10). A short video or screenshot from a reference game is enough. |
| Gamepad (Xbox or PlayStation) | Hardware | For input testing. |

### Work this week
- `IA_Player` Input Actions (keyboard/mouse + gamepad): move, sprint, jump, roll, interact, secondary, attack.
- Kinematic character controller with all four moves, values from `Settings_Movement`.
- Character states for carrying, interacting and downed as stubs.
- `AC_Player` with a locomotion blend tree; third-person camera following the local player only.

### Networking
- [_Movement_Module › Networking](../Technical_Design/Movement/_Movement_Module.md#networking). The roll is replicated now so that Week 10 combat can trust it.
- Input and camera are enabled only for the owning client.

### Done when
- 2–4 local instances move, sprint, jump and roll; each sees the others' animations correctly, without jitter at the network tick rate.

---

## Week 3 — Steam Lobby & Networking Spike (Go / No-Go Gate)

**Goal:** Play over the internet through Steam, and verify the networking stack before building gameplay on it.

### Required sources

Specs: [F07_Co_Op](../GDD/01_Features/F07_Co_Op.md) · [_Networking_Module](../Technical_Design/Networking/_Networking_Module.md) · [Network_Architecture §8](../Technical_Design/Architectures/Network_Architecture.md#8-wire-format-and-budgets)

| Source | Type | Notes |
|---|---|---|
| 2–4 Steam accounts on separate machines (at least 2 locations / networks) | Test setup | For relay and latency tests. |
| Testers available for one 30-minute session | People | 4 players ideally, 2 minimum. |
| Main menu / lobby layout sketch | Design | *Placeholder OK* — functional uGUI is enough; final style comes later. |

### Work this week
- `Armotheca.Networking`: Steam lobby create, invite friends (Steam overlay), join by invite, lobby member list (`Lobby_Screen`, `Player_Widget`), host starts the game.
- Disconnect and rejoin flow; host leaving ends the session for everyone.
- Lag/packet-loss simulation settings for local tests (PurrNet `NetworkSimulation`).
- Network stats overlay (debug only): RTT, bytes in/out per second, tick.
- Run the spike checklist below and write the results into this section, with RTT and bandwidth for 2 and 4 players.

### Spike checklist
1. Host a session on Unity 6.3 LTS with the pinned PurrNet release and `SteamTransport`; join through a Steam lobby; disconnect and rejoin, and confirm the rejoining player gets their own identity back.
2. Load a realm as a private scene for one player while another stays in the workshop; confirm the workshop player neither loads the realm nor receives its traffic. Load two different realms (two doors) and confirm they stay separate.
3. Measure round-trip time and bandwidth with 4 players over Steam relay.

### Done when
- The spike checklist passes and its results are written down.
- **Gate:** if PurrNet or its Steam transport fails on Unity 6.3, stop and decide on a fallback networking solution before Week 4.

---

## Week 4 — Interaction & Carry Model

**Goal:** Players physically pick up, carry, drop, place and hand over items, and every player sees who holds what.

### Required sources

Specs: [M_Inventory_Player](../GDD/02_Systems/Inventory/M_Inventory_Player.md) · [M_Instant_Interaction](../GDD/02_Systems/Interaction/M_Instant_Interaction.md) · [M_Targeting](../GDD/02_Systems/Interaction/M_Targeting.md) · [UI_Interaction_Prompt](../GDD/05_UI/Hud/UI_Interaction_Prompt.md) · [_Interaction_Module](../Technical_Design/Interaction/_Interaction_Module.md) · [Interaction balancing](../GDD/06_Balancing/Interaction.md)

| Source | Type | Notes |
|---|---|---|
| Carried test items: `SM_Common_IronOre`, `SM_Common_BogOakLog`, `SM_Common_Crate` | Static meshes | *Placeholder OK.* Pivot at grip point. |
| Carry clips: `A_Player_CarryIdle`, `A_Player_CarryWalk`, `A_Player_PickUp`, `A_Player_Place`; Avatar Mask `AM_Player_UpperBody` | Animations | *Placeholder OK* (arms-forward pose). |
| Prompt font and frame: `FNT_<Family>_Regular`, `UI_Frame_Prompt_9S`, gamepad/keyboard button glyph sprites | UI | *Placeholder OK* (TMP default font). |
| Display names of the Phase 1 items (raw → processed → weapon) | Data | Items: [_Item_List](../GDD/03_Entities/Items/_Item_List.md). Can be finalized in Weeks 6–8. |

### Work this week
- `Armotheca.Interaction`: target selection, one `Interact_Prompt` with verb + object name, reasons for invalid actions.
- `ItemDefinition` ScriptableObjects and networked world item prefab.
- Hands, weapon slot and backpack; carrying blocks roll and attack and slows the player.
- Instant interactions: pick up, drop, place/snap into socket, take, hand over to teammate, generic open/use.
- Generic `ItemSocket` component for counters, crates and later stations.

### Networking
- [_Interaction_Module › Networking](../Technical_Design/Interaction/_Interaction_Module.md#networking). Held items are visible on every client.

### Done when
- Two players can pass an item back and forth, place it in a crate socket, take it out, and a client joining afterwards sees the item in the correct place.
- A player who disconnects leaves the items they held where they stood.

---

## Week 5 — Continuous Interactions, Station Framework & Workshop Greybox

**Goal:** Hold-to-work interactions with cooperative helpers, a reusable workstation base, and a workshop layout to place stations in.

### Required sources

Specs: [M_Continuous_Interaction](../GDD/02_Systems/Interaction/M_Continuous_Interaction.md) · [L00_Workshop](../GDD/04_Locations/L00_Workshop/L00_Workshop.md) · [_Processing_Module](../Technical_Design/Processing/_Processing_Module.md) · [Interaction balancing](../GDD/06_Balancing/Interaction.md#continuous-interaction)

| Source | Type | Notes |
|---|---|---|
| Workshop layout plan (top-down sketch): door wall (Threshold of Portals), mailbox, forge corner, wood corner, extractor, assembly bench, storage crates | Design | Required — even a hand drawing with rough sizes. Doorways ≥1.4 m × 2.4 m. |
| Modular architecture kit: walls 2 m / 4 m, floor tile, beam, doorway | Static meshes | *Placeholder OK* (ProBuilder greybox). |
| Storage crate `SM_Shop_StorageCrate` | Static mesh | *Placeholder OK.* |
| Progress bar sprites `UI_Bar_Progress`, `Fill` | UI | *Placeholder OK.* |
| Work loop clip `A_Player_WorkGeneric` | Animation | *Placeholder OK.* |

### Work this week
- Continuous interactions with kept progress, interruption, cooperative helpers and exclusive objects (`Busy` prompt).
- `Workstation` base: sockets, state machine, recipe lookup (`ProcessingRecipe` assets), world-space progress `Marker`.
- Storage crate holding raw resources (backpack unload per item / hold to unload all).
- `Workshop` greybox scene built from the layout plan, with lighting placeholder.

### Networking
- [_Interaction_Module](../Technical_Design/Interaction/_Interaction_Module.md#networking) and [_Processing_Module](../Technical_Design/Processing/_Processing_Module.md#networking) › Networking. A helper who disconnects is removed from the helpers.

### Done when
- Two players hold-work a test station together and finish it faster than one; the workshop greybox is walkable with all station spots marked.

---

## Week 6 — Blade Pipeline: Smelting Forge, Anvil, Quenching Basin

**Goal:** Iron Ore becomes an Iron Blade with a Quality value produced by player skill.

### Required sources

Specs: [M_Resource_Processing](../GDD/02_Systems/Processing/M_Resource_Processing.md) (blades) · [M_Processing_Mini_Game](../GDD/02_Systems/Processing/M_Processing_Mini_Game.md) · [M_Quality](../GDD/02_Systems/Crafting/M_Quality.md) · [Processing balancing](../GDD/06_Balancing/Processing.md) · [Crafting › Payload Damage](../GDD/06_Balancing/Crafting.md#payload-damage)

| Source | Type | Notes |
|---|---|---|
| `SM_Shop_SmeltingForge` with `Part_Bellows`, `Socket_Input`, `Interact_Point` | Workstation mesh | *Placeholder OK* for week; sockets as named empties. |
| `SM_Shop_Anvil` with `Socket_Input`, `Interact_Point` | Workstation mesh | *Placeholder OK.* |
| `SM_Shop_QuenchingBasin` with `Socket_Input`, `Socket_Output` | Workstation mesh | *Placeholder OK.* |
| Tongs `SM_Shop_Tongs`, items `SM_Common_HotIngot_Iron`, `SM_Weapon_Blade_Iron` (pivot at connection point) | Static meshes | *Placeholder OK*, but the blade must follow the standard connector rule ([Items › Weapon Components](../Art_Direction/01_Shared/Items.md#weapon-components)). |
| Clips: `A_Player_PumpBellows`, `A_Player_HammerStrike` | Animations | *Placeholder OK.* |
| Heat glow `VFX_Forge_Heat`, sparks `VFX_Anvil_Sparks`, steam `VFX_Quench_Steam` | VFX | *Placeholder OK.* |
| SFX: `SFX_Shop_Bellows_Pump_01`, `SFX_Shop_Anvil_Strike_01..03`, `SFX_Shop_Quench_Hiss_01` | Audio | *Placeholder OK* (free library sounds). |
| Anvil cursor speed and target zone sizes (Perfect / Good) | Data / Design | Required: [Processing › Anvil Strike](../GDD/06_Balancing/Processing.md#anvil-strike). |

### Work this week
- Forge: load ore → pump bellows → Hot Ingot.
- Tongs transfer of the hot ingot to the anvil.
- Anvil timing mini-game (sweeping cursor, world-space UI) with its skip / accessibility path.
- Quenching Basin locks the blade; the output carries Quality and material.
- Pure quality rules with tests.

### Networking
- [_Processing_Module › Networking](../Technical_Design/Processing/_Processing_Module.md#networking). Other players see the cursor, the strikes and the bellows animation (cosmetic).

### Done when
- Player A pumps bellows while Player B strikes; the resulting blade shows the same Quality on both screens.

---

## Week 7 — Foundation & Core Pipelines: Lathe, Carving Bench, Extractor, Distiller

**Goal:** Bog Oak becomes a Hilt / Short Shaft / Long Shaft, and mob essence becomes an Aether Core — reusing the Week 5 framework.

### Required sources

Specs: [M_Resource_Processing](../GDD/02_Systems/Processing/M_Resource_Processing.md) (foundations, cores) · [M_Processing_Mini_Game](../GDD/02_Systems/Processing/M_Processing_Mini_Game.md) · [Processing balancing](../GDD/06_Balancing/Processing.md) · [Crafting › Payload Damage](../GDD/06_Balancing/Crafting.md#payload-damage)

| Source | Type | Notes |
|---|---|---|
| `SM_Shop_Lathe` with `Part_LatheChuck`, `SM_Shop_CarvingBench` | Workstation meshes | *Placeholder OK.* |
| `SM_Shop_ArcaneExtractor` (mortar), `SM_Shop_PurityDistiller` with `Part_Valve` | Workstation meshes | *Placeholder OK.* |
| Items: `SM_Weapon_Hilt_BogOak`, `SM_Weapon_ShortShaft_BogOak`, `SM_Weapon_LongShaft_BogOak` (each with `Socket_Payload`), `SM_Common_VerdantEssence`, `SM_Weapon_Core_Verdant` | Static meshes | *Placeholder OK*, connector sizes must match across materials. |
| Clips: `A_Player_Chisel`, `A_Player_Polish`, `A_Player_TurnValve` | Animations | *Placeholder OK.* |
| SFX/VFX: wood shavings, lathe hum, bubbling distiller, core crystallize glow | Audio / VFX | *Placeholder OK.* |
| Distiller temperature drift speed | Data / Design | Required: [Processing › Holding the Spirit](../GDD/06_Balancing/Processing.md#holding-the-spirit) (heat regulation until 2026-12-28). |

### Work this week
- Lathe: load log → choose output (Hilt / Short Shaft / Long Shaft) → hold chisel → Carving Bench.
- Extractor: load essence → maceration → Distiller heat-regulation mini-game → Aether Core.
- `ProcessingRecipe` assets for every Bog Oak part and the Verdant Core.
- Debug spawner (dev only) to drop any raw item into the workshop for testing without realms.

### Networking
- [_Processing_Module › Networking](../Technical_Design/Processing/_Processing_Module.md#networking): output choice and the shared distiller gauge.

### Done when
- A hilt, a short shaft, a long shaft and a core can be produced by any player, with consistent Quality on host and client.

---

## Week 8 — Assembly Bench & Weapons

**Goal:** Two components become a finished, named weapon that can be equipped.

### Required sources

Specs: [M_Assembly](../GDD/02_Systems/Crafting/M_Assembly.md) · [M_Weapon_Naming](../GDD/02_Systems/Crafting/M_Weapon_Naming.md) · [UI_Assembly_Bench](../GDD/05_UI/World/UI_Assembly_Bench.md) · [_Crafting_Module](../Technical_Design/Crafting/_Crafting_Module.md) · [Crafting balancing](../GDD/06_Balancing/Crafting.md)

| Source | Type | Notes |
|---|---|---|
| `SM_Shop_AssemblyBench` with `Socket_Foundation`, `Socket_Payload`, `Socket_Output` (riser), `Interact_Point` | Workstation mesh | *Placeholder OK.* |
| `SM_Shop_RunedMallet` | Static mesh | *Placeholder OK.* |
| Lock animation of the bench, `A_Player_MalletStrike` | Animation | *Placeholder OK.* |
| Flawless glow `VFX_QualityGlow_Flawless` | VFX | *Placeholder OK.* |
| Hologram preview style | UI | *Placeholder OK* — data must be correct, styling can come later. |
| Equipped weapon attachment points on the character: `Socket_HandRight`, `Socket_Back` | Rig | Required on the final character; placeholder bones OK. |

### Work this week
- Pure assembly and naming rules; EditMode tests for every pair and rejection.
- Bench sockets accept only their part type; a mallet strike assembles; the weapon appears on the output riser.
- World-space hologram preview showing predicted name, Quality tier and Base Damage before locking.
- Weapons go to hands on pickup; `[Q] Equip` swaps with the weapon slot; equipped weapon visible on the character.

### Networking
- [_Crafting_Module › Networking](../Technical_Design/Crafting/_Crafting_Module.md#networking). Every client renders the equipped weapon of every player.

### Done when
- Player A places a blade, Player B places a hilt, either strikes the mallet; both see the same named sword with the same stats, and either can equip it.

---

## Week 9 — Mailbox, Letters & Gold

**Goal:** Adventurers Guild letters arrive, can be read and pinned, and weapons are delivered for gold.

### Required sources

Specs: [M_Letter_Flow](../GDD/02_Systems/Orders/M_Letter_Flow.md) · [M_Commission_Criteria](../GDD/02_Systems/Orders/M_Commission_Criteria.md) · [E_Adventurers_Guild](../GDD/03_Entities/NPCs/Clients/E_Adventurers_Guild/E_Adventurers_Guild.md) · [UI_Letter_Commission_Board](../GDD/05_UI/World/UI_Letter_Commission_Board.md) · [UI_Pinned_Letter](../GDD/05_UI/Hud/UI_Pinned_Letter.md) · [_Orders_Module](../Technical_Design/Orders/_Orders_Module.md) · [Orders balancing](../GDD/06_Balancing/Orders.md)

| Source | Type | Notes |
|---|---|---|
| `SM_Shop_MailboxNexus` (arrival tube + board) and `SM_Shop_OutgoingTube` | Static meshes | *Placeholder OK.* |
| `SM_Common_Letter` | Static mesh | *Placeholder OK.* |
| Letter Board UI: `PF_UI_Letter_Widget`, frames, `UI_Icon_WeaponType_*`, `UI_Icon_Element_*` | UI sprites / prefabs | *Placeholder OK* (functional layout first). |
| 5–10 flavor texts for Guild letters | Writing | Required. |
| SFX: `SFX_Shop_Mailbox_Arrive_01`, `SFX_Shop_Dispatch_Success_01`, `SFX_Shop_Dispatch_Reject_01` | Audio | *Placeholder OK.* |
| Gold counter placement on the HUD | Design | *Placeholder OK.* |

### Work this week
- `Archetype_AdventurersGuild` data and letter generator (only weapons buildable from Phase 1 materials).
- `LetterBoard_WorldUI` with letter queue, dossier, timers; pin to `Gameplay_Hud`.
- Outgoing Tube dispatch: choose a target letter, verify as a pure function with tests; reject with a reason.
- Shared gold treasury and the Flawless bonus.

### Networking
- [_Orders_Module › Networking](../Technical_Design/Orders/_Orders_Module.md#networking). The treasury is shared; pinning is local to each player.

### Done when
- A letter appears for everyone, a matching weapon delivered by a client pays gold visible to all; a wrong weapon is rejected with the correct reason.

---

## Week 10 — Combat (Player Side), Health, Downed & Revive

**Goal:** Players can fight with swords and wands/staves, take damage, go down and be revived.

### Required sources

Specs: [_Combat_System](../GDD/02_Systems/Combat/_Combat_System.md) · [M_Sword_Swing](../GDD/02_Systems/Combat/M_Sword_Swing.md) · [M_Magic_Orb](../GDD/02_Systems/Combat/M_Magic_Orb.md) · [M_Health_And_Downed](../GDD/02_Systems/Combat/M_Health_And_Downed.md) · [_Combat_Module](../Technical_Design/Combat/_Combat_Module.md) · [Combat balancing](../GDD/06_Balancing/Combat.md)

| Source | Type | Notes |
|---|---|---|
| Clips: `A_Player_SwordSwing_01`, `A_Player_SwordSwing_02`, `A_Player_CastOrb`, `A_Player_HitReact`, `A_Player_Downed`, `A_Player_Revive`; `AOC_Player_Staff` (two-handed) | Animations | *Placeholder OK.* |
| Orb VFX per element used in Phase 1: `VFX_Element_Physical_Orb`, `VFX_Element_Arcane_Orb`, impact `VFX_Hit_Orb`, `VFX_Hit_Sword` | VFX | *Placeholder OK.* |
| SFX: swing whoosh, sword impact (iron), orb cast, orb impact, player hurt, downed | Audio | *Placeholder OK.* |
| Training dummy `SM_Common_TrainingDummy` | Static mesh | *Placeholder OK.* |
| Health bar `Health_Bar` and downed/revive markers | UI | *Placeholder OK.* |

### Work this week
- `Armotheca.Combat`: the sword chain and the magic orb, values from `AttackProfile_SwordSwing` / `AttackProfile_MagicOrb`; the starter weapon.
- `IDamageable`, player health, invulnerability windows, hit-stop and flash feedback.
- Downed state with bleed-out and cooperative revive; ejection hook (wired to realms in Week 11).
- Training dummy in the workshop sandbox.

### Networking
- [_Combat_Module › Networking](../Technical_Design/Combat/_Combat_Module.md#networking): host-authoritative damage, no client-side hit claims.

### Done when
- Two players hit the dummy with sword and wand and see the same results; a player downed by a debug damage command is revived by a teammate.

---

## Week 11 — Magic Door, Verdant Realm & Resource Nodes

**Goal:** Players open the first door, enter the Verdant Corruption, harvest nodes and come back.

### Required sources

Specs: [M_Door_Lifecycle](../GDD/02_Systems/Exploration/M_Door_Lifecycle.md) · [M_Realm_Instancing](../GDD/02_Systems/Exploration/M_Realm_Instancing.md) · [M_Node_Spawning](../GDD/02_Systems/Exploration/M_Node_Spawning.md) · [M_Harvesting](../GDD/02_Systems/Exploration/M_Harvesting.md) · [L01_Verdant_Corruption](../GDD/04_Locations/L01_Verdant_Corruption/L01_Verdant_Corruption.md) · [Door_Instances](../Technical_Design/Exploration/Door_Instances.md) · [Realm_Loading](../Technical_Design/Exploration/Realm_Loading.md) · [Resource_Nodes](../Technical_Design/Exploration/Resource_Nodes.md) · [Exploration balancing](../GDD/06_Balancing/Exploration.md)

| Source | Type | Notes |
|---|---|---|
| `SM_Shop_MagicDoor` frame with rune emission mask (`T_Shop_MagicDoor_E`), portal surface `SG_PortalSurface` / `VFX_Portal_Swirl` | Mesh / Shader / VFX | *Placeholder OK* (AF_4 is the reference). |
| `SM_Realm_ExitPortal` | Static mesh | *Placeholder OK.* |
| Verdant realm layout plan: Entry (Exit Portal), Outer Grounds, node spawn points, mob spawn zones (Deep Grounds and Apex Arena can be blocked off) | Design | Required — top-down sketch with rough sizes. |
| Verdant environment kit (ground, rocks, trees, bramble walls) | Static meshes | *Placeholder OK* (greybox). |
| `SM_Verdant_Node_BogOak` and `SM_Verdant_Node_IronVein`, each in states intact / damaged / broken (same pivot) | Static meshes | *Placeholder OK.* |
| Tool props `SM_Common_Pickaxe`, `SM_Common_Axe`; clips `A_Player_Mine`, `A_Player_Chop` | Mesh / Animation | *Placeholder OK.* |
| Node strike VFX/SFX (chips, crunch) | VFX / Audio | *Placeholder OK.* |
| Drop tables of both nodes (Iron Ore + Flux chance; log count) | Data | Required: [Exploration › Nodes](../GDD/06_Balancing/Exploration.md#nodes); the Flux chance is not in balancing yet. |

### Work this week
- `Door_VerdantCorruption` + `Realm_VerdantCorruption` data; the full door lifecycle with expedition membership and member re-entry.
- `Realm_VerdantCorruption` scene; teleport through the door and back through the Exit Portal.
- Realm discarded when empty; health refills on return to the workshop.
- Node spawning on door open, with rare variants and the letter guarantee for node materials.
- Cooperative harvesting, node states, drops collected into the backpack on walk-over.

### Networking
- [Door_Instances](../Technical_Design/Exploration/Door_Instances.md#networking), [Realm_Loading](../Technical_Design/Exploration/Realm_Loading.md#networking) and [Resource_Nodes](../Technical_Design/Exploration/Resource_Nodes.md#networking) › Networking.

### Done when
- One player opens the door, both players enter within the window, each harvests a different node, one returns through the Exit Portal and the other stays; the realm is discarded when the second leaves.

---

## Week 12 — Bramble Stalker

**Goal:** The realm is dangerous: Bramble Stalkers chase, lunge, ambush harvesters and drop the essence needed for cores.

### Required sources

Specs: [E_Bramble_Stalker](../GDD/03_Entities/Mobs/Minor_Fauna/E_Bramble_Stalker/E_Bramble_Stalker.md) · [M_Mob_Spawning](../GDD/02_Systems/Exploration/M_Mob_Spawning.md) · [Mob_AI](../Technical_Design/Exploration/Mob_AI.md) · [Combat › Mobs](../GDD/06_Balancing/Combat.md#mobs)

| Source | Type | Notes |
|---|---|---|
| `SK_Mob_BrambleStalker` with generic rig | Skeletal mesh | *Placeholder OK* (clear wind-up parts for the telegraph). |
| Clips: `A_BrambleStalker_Idle`, `_Walk`, `_Run`, `_LungeWindUp`, `_Lunge`, `_HitReact`, `_Death`, `_AmbushWake` | Animations | *Placeholder OK.* |
| SFX: growl, lunge, hurt, death; VFX: telegraph flash, death burst | Audio / VFX | *Placeholder OK.* |
| Drop item meshes: `SM_Common_ThornedPelt`, `SM_Common_VerdantEssence` (from Week 7) | Static meshes | *Placeholder OK.* |
| `Mob_BrambleStalker` data: telegraph time, aggro range, drop table, group sizes | Data | Required: [Combat › Mobs](../GDD/06_Balancing/Combat.md#mobs), [Exploration › Mobs](../GDD/06_Balancing/Exploration.md#mobs). |

### Work this week
- `Armotheca.Exploration` mobs: Chaser behaviour (approach, telegraphed lunge), Ambusher variant hidden next to nodes.
- NavMesh for the Verdant realm (AI Navigation package).
- Spawn zones rolled on door open with the letter guarantee for mob drops; sword stagger; death drops.
- Bleeding out in a realm ejects the player to the workshop and leaves their cargo behind.
- Realm Pressure is **not** in Phase 1 (Phase 2) — keep a hook for it.

### Networking
- [Mob_AI › Networking](../Technical_Design/Exploration/Mob_AI.md#networking).

### Done when
- Two players fight a group of Bramble Stalkers in the realm; telegraphs and hits match on both screens; a killed stalker drops Verdant Essence that can be carried home and processed into a core.

---

## Week 13 — Integration, Playtest & Performance

**Goal:** The complete Phase 1 loop runs end-to-end in co-op, and the art budgets are validated.

### Required sources

Specs: [Technical Overview §2](../Technical_Design/Technical_Overview.md#2-target-specifications) · [Performance_Architecture §7](../Technical_Design/Architectures/Performance_Architecture.md#7-process)

| Source | Type | Notes |
|---|---|---|
| Playtesters: one 2-player and one 4-player session over Steam | People | Required. |
| Any final assets that are ready (characters, stations, nodes, mob) | Art | Optional — swapped in to test the budgets. |
| Minimum-spec PC and (if available) Steam Deck | Hardware | For the performance check. |
| Feedback form / questions for testers | Design | *Placeholder OK.* |

### Work this week
- Full loop pass, timed against the Phase Goal.
- Fix integration bugs and desyncs found in playtests; tune timings in data assets.
- Performance capture: FPS, draw calls, triangles in workshop and realm vs scene budgets; network bandwidth with 4 players vs the Week 3 baseline.
- Update GDD open questions answered during Phase 1 and the Phase 2 backlog.
- Buffer for any slipped week.

### Networking
- 4-player session with simulated latency (100–150 ms) and 1–2% packet loss; late join into a running workshop; host quitting ends the session cleanly.

### Done when
- The Phase Goal is met in a **2-player Steam session**, and a 4-player session completes the loop without desync or blocking bugs.
