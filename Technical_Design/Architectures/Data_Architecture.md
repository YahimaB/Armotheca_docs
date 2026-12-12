---
id: Data_Architecture
type: architecture
level: data
status: Draft
---

# Data Architecture

> **Map:** [_Architecture_Map](_Architecture_Map.md) · **Overview:** [Technical Overview §2–3](../Technical_Overview.md#2-target-specifications) · **Design:** balancing sheets in [GDD/06_Balancing](../../GDD/06_Balancing/Crafting.md) · **Naming:** [Assets Naming §5](../../Guidelines/Assets_Naming.md#5-data-assets-scriptableobjects) · **Related:** [_Core_Module](../Core/_Core_Module.md) · [_Progression_Module](../Progression/_Progression_Module.md) · [Gameplay_Architecture](Gameplay_Architecture.md)

The data view: which kinds of data exist, who owns each, how design data becomes runtime state, and how state is identified, replicated and saved. Field-level definitions are in each module doc's Data section; values are in the balancing sheets.

---

## 1. Data Categories

Six categories with different owners, lifetimes and mutability. Most data bugs come from treating one category as another.

```mermaid
flowchart LR
    BAL["Balancing sheets<br/>GDD/06_Balancing"]
    subgraph BUILD["Build time: immutable"]
        DEF["Definitions<br/>ScriptableObject assets"]
        CAT["Definition catalog<br/>ID to definition, hash"]
    end
    subgraph HOSTRT["Host runtime: authoritative"]
        MODEL["Runtime models<br/>plain C#"]
    end
    subgraph WIRE["Every peer"]
        REPL["Replicated state<br/>SyncVar, SyncList"]
        DERIVED["Derived view state<br/>countdowns, previews"]
    end
    SAVE[("Save file<br/>host disk")]
    LOCAL[("Local settings<br/>each machine")]

    BAL -->|"entered by designers"| DEF
    DEF --> CAT
    CAT --> MODEL
    MODEL -->|"map to compact values"| REPL
    REPL --> DERIVED
    CAT --> DERIVED
    MODEL -->|"snapshot"| SAVE
    SAVE -->|"load on host"| MODEL
    LOCAL -.-> DERIVED
```

| Category | Mutable | Owner | Lifetime | Example |
| --- | --- | --- | --- | --- |
| **Definitions** | Never at runtime | Designers, through assets | Build | `MobDefinition`, `ProcessingRecipe`, `ShopTierDefinition` |
| **Runtime models** | By host rules only | The module's authority component | Session, realm or interaction | Order book, `QualityAccumulator`, `ExpeditionModel`, the progression `Wallet` |
| **Replicated state** | Written by host (owner for movement) | Same component | Same as its model | `SyncVar<DoorState>`, health, letters list |
| **Derived view state** | Recomputed locally | Presentation | Until the source changes | Countdown text, weapon preview stats, progress bar |
| **Persistent state** | On save | Save service (Progression) | Across sessions | Tier, currencies, owned doors, catalysts |
| **Local settings** | By the local player | Settings service (Core) | Across sessions, per machine | Key bindings, volume, accessibility options |

---

## 2. Definitions

`*Definition`, `*Settings`, `*Profile`, `*Table` and `*Recipe` ScriptableObjects ([Assets Naming §5–6](../../Guidelines/Assets_Naming.md#5-data-assets-scriptableobjects)).

- **Immutable at runtime.** Code never writes to a definition. In the Editor a write to a ScriptableObject persists to disk after Play Mode, which turns a gameplay bug into corrupted design data. Fields are private and serialized, exposed through read-only properties; collections are exposed as `IReadOnlyList<T>`.
- **Values come only from balancing sheets.** A definition field maps to one balancing table column, recorded in the module doc's Data section. No tuning literal in code ([docs rule 2](../../.claude/skills/docs-technical-design/SKILL.md)).
- **No behaviour beyond derivation.** A definition may expose computed read-only values (a tier from a quality number); decisions belong to rules.
- **References follow the module graph** ([Module_Architecture §3](Module_Architecture.md#3-dependency-rules)). A reference to a higher module's definition is stored as an ID.
- **Authoring-time validation, three levels:**
  1. `OnValidate` on the asset: ranges, required references, ID matches the asset name.
  2. Editor validator (`Armotheca.Editor`): cross-asset checks, run from a menu and before a build.
  3. EditMode data tests: the same checks in CI, so a broken asset fails the build, not a play session.

Cross-asset checks include: IDs unique per definition type; every ID referenced by a table, recipe or drop entry exists; spawn tables cover every band their realm scene uses; every recipe's output material allows the output kind.

---

## 3. Identity and the Definition Catalog

Everything that crosses a boundary (network, save file, module) is referred to by ID, never by object reference.

| Identity | Form | Scope | Used in |
| --- | --- | --- | --- |
| Definition ID | String, the identity part of the asset name (`IronVein` from `Node_IronVein`) | Stable across builds | Saves, logs, authoring, cross-module references |
| Wire ID | 16-bit index into the catalog for that definition type | One build | Network messages only |
| Network object | PurrNet network identity | One session | References between spawned objects |
| Player | PurrNet `PlayerID` in the shell; a plain value in rules | One session (stable across rejoin) | Membership, leases, ownership |
| Runtime entity without an object (a letter) | Host-issued incrementing integer | One session | Intents that target it |

**Definition catalog** (Registry pattern), a Core service:

- Built by an editor step that collects every definition asset into a catalog asset, sorted by type and ID. Nobody maintains the list by hand, and `Resources.LoadAll` is not used.
- At boot it builds `ID → definition` and `wire ID ↔ definition` lookups and computes a **catalog hash** over types, IDs and order. The hash is part of the join version check ([Network_Architecture §7](Network_Architecture.md#7-session-lifecycle)), which is what makes wire IDs safe.
- Lookups are typed (`catalog.Get<MobDefinition>(id)`), return in O(1), and fail loudly on a missing ID in development.
- Renaming a definition changes its ID and therefore breaks saves that contain it. A rename needs a save migration entry (§6) and is called out in review ([Assets Naming §1 rule 7](../../Guidelines/Assets_Naming.md#1-general-rules)).

The module docs currently pass string IDs everywhere (`DropEntry.ItemId`, `OwnedDoorIds`). That remains correct for rules, saves and logs; the catalog adds the compact wire form and the validation.

---

## 4. Runtime Models

- **Plain C#.** No `MonoBehaviour`, no PurrNet type, no reference to a scene object. A model can be constructed, mutated and compared in an EditMode test.
- **Value objects are `readonly struct`** with value equality (`WeaponComponentData`, results of rules). They are copied freely and never aliased.
- **Entities with identity are classes** owned by exactly one component (the order book owns its orders). Other code receives read-only views or copies.
- **Models hold definition references or IDs, never copies of definition values**, so a value has one source.
- **Invariants live in the model**, not in its callers: a station model refuses a second workpiece; a wallet refuses to go negative. The authority component guards the intent, the model guards itself.
- **Derived values are not stored** when they are cheap to compute (`Tier` from `Quality`). Stored derived values go stale.

---

## 5. Three Representations

One piece of state can exist in three shapes. Each shape has one job, and the mapping between them is explicit code in the module that owns the state.

```mermaid
classDiagram
    direction LR
    class ShopProgressionManager {
        <<Runtime model and authority>>
        TierIndex
        Wallet
        ownedDoorIds
    }
    class ProgressionNetState {
        <<Wire shape>>
        byte tier
        int gold
        int reputation
        ushort[] ownedDoorWireIds
    }
    class ProgressionSaveData {
        <<Save shape>>
        int TierIndex
        int Gold
        int Reputation
        string[] OwnedDoorIds
    }
    class SaveGame {
        <<Save root>>
        int schemaVersion
        string buildVersion
        sections by module
    }
    ShopProgressionManager --> ProgressionNetState : map on change
    ShopProgressionManager --> ProgressionSaveData : Capture
    ProgressionSaveData --> ShopProgressionManager : Restore
    SaveGame *-- ProgressionSaveData
```

`ProgressionSaveData` and `Capture` / `Restore` are in [_Progression_Module](../Progression/_Progression_Module.md#unity-c-reference-code). `ProgressionNetState` and `SaveGame` are not in the reference code yet: the module samples do not replicate, and the save service is not written.

| Shape | Optimised for | Identifies definitions by | Changes when |
| --- | --- | --- | --- |
| Runtime model | Rules: clarity and invariants | Reference or string ID | Rules change |
| Wire shape | Size and delta-friendliness | Wire ID | Replication needs change; must match on all peers of a build |
| Save shape | Stability across versions | String ID | Rarely; every change needs a migration |

- The wire and save shapes are deliberately separate types even when they look alike today. Coupling them means a bandwidth optimisation breaks old saves, or a save migration changes network traffic.
- ScriptableObjects, `MonoBehaviour`s and PurrNet types are never serialized into a save.

---

## 6. Persistence

Only the host saves ([_Progression_Module](../Progression/_Progression_Module.md#technical-specifications)). The save lives in Progression, in two parts: `SaveStore` (application) is the only code that touches the file system for game state (Repository pattern), so the menu can ask whether a save exists; `SessionSave` (session) collects the sections of the running game and decides when to write. The diagram shows both as one service.

```mermaid
sequenceDiagram
    autonumber
    participant TR as Trigger (tier upgrade, commission, leave)
    participant SS as Save service (host)
    participant MO as Module save sections
    participant TP as Thread pool
    participant FS as File system

    TR->>SS: RequestSave(reason)
    SS->>SS: Coalesce requests in the same frame
    SS->>MO: Capture() on main thread
    MO-->>SS: Plain snapshot objects (copies)
    SS->>TP: Serialize snapshot
    TP->>FS: Write to temporary file, flush
    TP->>FS: Keep previous save as backup
    TP->>FS: Atomically replace save with temporary file
    TP-->>SS: Done or failed
    SS->>SS: Back on main thread, raise OnSaved or OnSaveFailed
```

- **Sections per module** (Memento pattern). A module that persists state implements `ISaveSection`, declared in [Progression](../Progression/_Progression_Module.md#unity-c-reference-code) (`Capture()` returns its save shape, `Restore()` applies one). Endgame contributes its catalyst set this way without Progression knowing Endgame ([_Endgame_Module](../Endgame/_Endgame_Module.md#technical-specifications)).
- **Snapshot on the main thread, write off it.** Capturing copies is cheap; serialization and disk I/O run on the thread pool, so a save never causes a frame hitch during play.
- **Atomic and recoverable.** Write to a temporary file, then replace; keep one backup. A crash or power loss mid-write leaves the previous save intact. On load, a corrupt save falls back to the backup and tells the player.
- **Versioned.** `schemaVersion` in the root; on load, migrations run in sequence from the file's version to the current one (one small function per version step). Unknown fields are ignored, missing fields take defaults, so adding a field is not a migration.
- **Format behind an interface.** The JSON-vs-binary decision ([Overview §8](../Technical_Overview.md#8-open-technical-decisions)) is confined to one serializer class; sections and callers are unaffected by it.
- **Load is validated like network input.** IDs are resolved through the catalog; unknown IDs are dropped with a logged warning instead of producing null references later.
- **Triggers** are the ones in [_Progression_Module](../Progression/_Progression_Module.md#technical-specifications), plus leaving the session. There is no timer-based autosave while state can only change at those points.
- **Location:** `Application.persistentDataPath`. Steam Cloud can sync that folder without code changes.

**Not saved:** anything inside a realm, carried items, station contents, active letters. Whether an interrupted session restores any of these is a design question for [F07_Co_Op](../../GDD/01_Features/F07_Co_Op.md); the architecture supports it by adding sections.

---

## 7. Randomness

- One `System.Random` per **stream**, created on the host from a logged seed. Streams are separated by concern so they do not disturb each other:

| Stream | Seeded from | Used by |
| --- | --- | --- |
| Node placement | Realm seed + stream constant | [Resource_Nodes](../Exploration/Resource_Nodes.md) |
| Mob population and wandering spawns | Realm seed + stream constant | [Mob_AI](../Exploration/Mob_AI.md) |
| Drops | Realm seed + stream constant | [DropRoller](../Core/_Core_Module.md#shared-types) |
| Letter generation | Session seed | [Orders](../Orders/_Orders_Module.md) |

- The realm seed is generated per door opening ([Realm_Loading](../Exploration/Realm_Loading.md)) and written to the log together with the build version, so a reported realm can be reproduced.
- Rules take the stream as a parameter; they never create one and never use `UnityEngine.Random`.
- Presentation-only randomness (pitch variation, particle seeds) uses any local source and is never read by rules.

---

## 8. Asset References and Memory

A hard reference from a definition to a prefab, mesh, texture or audio clip loads that asset whenever the definition is loaded. Because the catalog is loaded at boot, the reference chain decides what is in memory for the whole session.

| Asset group | Referenced from | Loaded | Consequence |
| --- | --- | --- | --- |
| Rule data (numbers, IDs, enums) | Definitions | Always | Negligible |
| Networked prefabs (characters, mobs, nodes, world items) | Definitions and PurrNet's network prefab list | Always | Their meshes, textures and animations are resident for the session; this set must stay within budget |
| Realm environment art, lighting, NavMesh | The realm scene | With the realm scene | The main memory cost, paid only while the realm is loaded ([Door_Instances](../Exploration/Door_Instances.md#technical-specifications) budget) |
| Workshop art | `Workshop` scene | With the session | — |
| VFX, audio clips, UI sprites | Views and prefabs that use them | With their prefab or scene | Large audio (music, ambience) is streamed, not loaded |

Rules:

- **Keep heavy, realm-specific assets out of always-loaded definitions.** A realm's music, ambience and environment VFX are referenced by the realm scene, not by `RealmDefinition`.
- **Definitions reference prefabs, prefabs reference art.** A definition never references a texture or mesh directly.
- **The resident set is measured.** A memory snapshot at the main menu and in the workshop is taken at each milestone ([Performance_Architecture §8](Performance_Architecture.md#8-process)).

Direct references are sufficient at the planned content size and avoid the complexity of asynchronous asset handles. Moving non-networked heavy assets to Addressables is the escape hatch if the resident set exceeds its budget; that would be a stack decision ([Open Technical Questions](#open-technical-questions)).

---

## 9. Ownership Summary

| Data | Module | Category | Replicated | Saved |
| --- | --- | --- | --- | --- |
| Movement settings, attack profiles | Movement, Combat | Definition | — | — |
| Character position, movement state | Movement | Runtime (owner) | Yes | No |
| Health | Combat | Runtime (host) | Yes | No |
| Carried items | Interaction | Runtime (host) | Yes | No |
| Materials, recipes | Crafting, Processing | Definition | — | — |
| Station and socket contents | Processing, Crafting | Runtime (host) | Yes | No |
| Archetypes | Orders | Definition | — | — |
| Active letters | Orders | Runtime (host) | Yes | No |
| Tiers | Progression | Definition | — | — |
| Tier, currencies, owned doors | Progression | Runtime (host) | Yes | **Yes** |
| Catalysts acquired | Endgame | Runtime (host) | Yes | **Yes** (section) |
| Doors, realms, nodes, mobs, tables | Exploration | Definition | — | — |
| Door state, realm instance, pressure | Exploration | Runtime (host) | Yes | No |
| Bindings, audio, accessibility | Core | Local settings | No | Local file |

---

## Testing Notes

- **EditMode, data:** the cross-asset checks of §2 over every definition in the project; catalog build is deterministic (same assets → same hash).
- **EditMode, save:** round trip (`Capture` → serialize → deserialize → `Restore`) equals the original for every section; each migration step has a fixture file from its version; a truncated file falls back to the backup; unknown IDs are dropped, not fatal.
- **EditMode, randomness:** same seed → same population and drops; adding a roll to one stream does not change another stream's output.
- **PlayMode:** saving during play adds no main-thread spike above the frame budget.

---

## Open Technical Questions

- Save format, JSON or binary: [Overview §8](../Technical_Overview.md#8-open-technical-decisions).
- Asset loading: direct references (current) or Addressables for non-networked heavy assets. Decide after the first memory measurement with two realms' content; if adopted it belongs in [Overview §1](../Technical_Overview.md#1-technology-stack-decided).
- Whether an interrupted session restores more than progression (design question, see §6).
- Localisation: definitions and rules already hold text keys (`DisplayNameKey`, `verb.place`), not display text. The string table behind those keys is not chosen; see [Presentation_Architecture](Presentation_Architecture.md#open-technical-questions).
