---
id: Data_Architecture
type: architecture
level: data
status: Draft
---

# Data Architecture

> **Map:** [_Architecture_Map](_Architecture_Map.md) · **Overview:** [Technical Overview §3](../Technical_Overview.md#3-architecture-principles) · **Design:** technical-only (no GDD system) · **Naming:** [Assets Naming §5](../../Guidelines/Assets_Naming.md#5-data-assets-scriptableobjects)

The data view: which kinds of data exist, who owns each, how design data becomes runtime state, and how state is identified and replicated. Field-level definitions are in each module doc's Data section.

The build holds one settings asset, no definition of game content and no save ([Rebuild_Plan](../../Development_Phases/Rebuild_Plan.md)). The rules below bind what comes; the sections on the catalog, the save and randomness wait.

**Contents:** [1. Data Categories](#1-data-categories) · [2. Definitions](#2-definitions) · [3. Identity and the Definition Catalog](#3-identity-and-the-definition-catalog) · [4. Runtime Models](#4-runtime-models) · [5. Three Representations](#5-three-representations) · [6. Persistence](#6-persistence) · [7. Randomness](#7-randomness) · [8. Asset References and Memory](#8-asset-references-and-memory) · [Testing Notes](#testing-notes)

---

## 1. Data Categories

Categories with different owners, lifetimes and mutability. Most data bugs come from treating one category as another.

| Category | Mutable | Owner | Lifetime | Built example |
| --- | --- | --- | --- | --- |
| **Definitions** | Never at runtime | Designers, through assets | Build | `NetworkSettings` (the asset `Settings_Network`) |
| **Runtime models** | By host rules only | The module's authority | Session | `LobbyRoster` |
| **Replicated state** | Written by the host | Same component | Same as its model | The member list every peer holds in `LobbyService.Members` |
| **Derived view state** | Recomputed locally | Presentation | Until the source changes | Seconds until a tick, from `IHostClock.SecondsUntil` |
| **Local settings** | By the local player | `UserSettingsService` (Core), in `PlayerPrefs` | Across sessions, per machine | Player name, volume, display options, the last address joined |

---

## 2. Definitions

`*Definition` and `*Settings` ScriptableObjects ([Assets Naming §5](../../Guidelines/Assets_Naming.md#5-data-assets-scriptableobjects)).

- **Immutable at runtime.** Code never writes to a definition. In the Editor a write to a ScriptableObject persists to disk after Play Mode, which turns a gameplay bug into corrupted design data. Fields are private and serialized, exposed through read-only properties (`[field: SerializeField] public ushort GamePort { get; private set; }`); collections are exposed as `IReadOnlyList<T>`.
- **Design values come only from balancing sheets.** A definition field maps to one balancing table column, recorded in the module doc's Data section. No tuning literal in code. Technical values, such as a port or a timeout, are set on the asset and listed in the module doc.
- **No behaviour beyond derivation.** A definition may expose computed read-only values; decisions belong to rules.
- **References follow the module graph** ([Module_Architecture §3](Module_Architecture.md#3-dependency-rules)). A reference to a higher module's definition is stored as an ID.
- **A definition reaches code through an installer:** the installer holds the asset in a serialized field and registers it in its scope (`builder.RegisterInstance(_settings)`), and whoever needs it injects it.

---

## 3. Identity and the Definition Catalog

Everything that crosses a boundary (network, module) is referred to by ID, never by object reference.

| Identity | Form | Scope | Used in |
| --- | --- | --- | --- |
| Player | PurrNet `PlayerID` in the shell; a plain `ulong` in rules and in what is sent (`LobbyMember.PlayerId`) | One session, and the same after a rejoin while the player's process lives | The member list, leases |
| Nobody | `PlayerBindings.Nobody` (`ulong.MaxValue`) | — | A lease nobody holds |
| Text | A key such as `session.full`, resolved by `GameTexts.Get` | Stable | Reasons a session gives; rules never hold display text |

The definition catalog, definition IDs and wire IDs are not back: they return with Items, which bring the first definitions of game content.

---

## 4. Runtime Models

- **Plain C#.** No `MonoBehaviour`, no reference to a scene object. A model can be constructed, mutated and compared in an EditMode test, as `LobbyRoster` is.
- **Value objects are structs** with public fields or read-only ones (`LobbyMember`). They are copied freely and never aliased.
- **Entities with identity are classes** owned by exactly one component or service. Other code receives read-only views (`IReadOnlyList<LobbyMember>`) or copies.
- **Models hold definition references or IDs, never copies of definition values**, so a value has one source.
- **Invariants live in the model**, not in its callers: `LobbyRoster` refuses a member beyond its size and never hands out a colour twice. The authority guards the intent, the model guards itself.
- **Derived values are not stored** when they are cheap to compute (`LobbyRoster.CanStart`, `LobbyInfo.IsFull`). Stored derived values go stale.

---

## 5. Three Representations

One piece of state can exist in three shapes: the runtime model (for rules), the wire shape (for size) and the save shape (for stability across versions). Each has one job, and the mapping between them is explicit code in the module that owns the state.

Built: the member list. `LobbyRoster` is the model; `LobbySnapshotMessage` is its wire shape; a lobby that is searched for gets a third, `LobbyInfo`, as JSON in a UDP answer. Nothing is saved.

---

## 6. Persistence

Not back: no game state is saved. The save returns with the first system that has state to keep.

The one thing a machine keeps is its settings: `UserSettingsService` writes `UserSettings` as JSON under one `PlayerPrefs` key whenever `Change` is called, and reads it when the application starts ([_Core_Module](../Core/_Core_Module.md#user-settings)).

---

## 7. Randomness

Not back: nothing in the build rolls. The streams return with the first system that does. The rule already binds: rules take a host-seeded `System.Random` as a parameter ([Gameplay_Architecture §7](Gameplay_Architecture.md#7-inputs-to-rules)).

One value is random today and is not a rule: a machine without a player name gets the default name and three digits from `UnityEngine.Random`.

---

## 8. Asset References and Memory

A hard reference from a definition to a prefab, mesh, texture or audio clip loads that asset whenever the definition is loaded.

- **Definitions reference prefabs, prefabs reference art.** A definition never references a texture or mesh directly.
- **Keep heavy assets out of what is always loaded.** What the root scope's prefab and its installers reference is in memory for as long as the application runs.

Budgets for what is resident, and the table of asset groups, return with the content they measure.

---

## Testing Notes

- **§4:** `SessionTests` hold the roster to its invariants ([_Networking_Module › Testing Notes](../Networking/_Networking_Module.md#testing-notes)).
- **§2:** `RegistrationTests` check that a settings asset an installer registers is there for every class that injects it ([Dependency_Injection › Testing Notes](../Core/Dependency_Injection.md#testing-notes)).
