---
id: Data_Architecture
type: architecture
level: data
status: Draft
---

# Data Architecture

> **Map:** [_Architecture_Map](_Architecture_Map.md) · **Overview:** [Technical Overview §3](../Technical_Overview.md#3-architecture-principles) · **Design:** technical-only (no GDD system) · **Naming:** [Assets Naming §5](../../Guidelines/Assets_Naming.md#5-data-assets-scriptableobjects)

The data view: which kinds of data exist, who owns each, how design data becomes runtime state, and how state is identified and replicated. Field-level definitions are in each module doc's Data section.

The rules below bind what is built and what comes ([Rebuild_Plan](../../Development_Phases/Rebuild_Plan.md)).

**Contents:** [1. Data Categories](#1-data-categories) · [2. Definitions](#2-definitions) · [3. Identity and the Definition Catalog](#3-identity-and-the-definition-catalog) · [4. Runtime Models](#4-runtime-models) · [5. Three Representations](#5-three-representations) · [6. Persistence](#6-persistence) · [7. Randomness](#7-randomness) · [8. Asset References and Memory](#8-asset-references-and-memory) · [Testing Notes](#testing-notes)

---

## 1. Data Categories

Categories with different owners, lifetimes and mutability. Most data bugs come from treating one category as another.

| Category | Mutable | Owner | Lifetime | Built example |
| --- | --- | --- | --- | --- |
| **Definitions** | Never at runtime | Designers, through assets | Build | `NetworkSettings` (the asset `Settings_Network`), `ItemDefinition` (the assets `Item_<ID>`) |
| **Runtime models** | By host rules only | The module's authority | Session | `LobbyRoster` |
| **Replicated state** | Written by the host | Same component | Same as its model | The member list every peer holds in `LobbyService.Members` |
| **Derived view state** | Recomputed locally | Presentation | Until the source changes | Seconds until a tick, from `IHostClock.SecondsUntil` |
| **Persistent state** | On save | `SessionSave` (Core), with a section in each module that keeps something | Across sessions, on the host's machine | `SaveFile` with the sections `treasury`, `floor`, `letters` |
| **Local settings** | By the local player | `UserSettingsService` (Core), in `PlayerPrefs` | Across sessions, per machine | Player name, volume, display options, the last address joined |

---

## 2. Definitions

`*Definition`, `*Settings` and `*Catalog` ScriptableObjects ([Assets Naming §5](../../Guidelines/Assets_Naming.md#5-data-assets-scriptableobjects)).

- **Immutable at runtime.** Code never writes to a definition. In the Editor a write to a ScriptableObject persists to disk after Play Mode, which turns a gameplay bug into corrupted design data. Fields are private and serialized, exposed through read-only properties (`[field: SerializeField] public ushort GamePort { get; private set; }`); collections are exposed as `IReadOnlyList<T>`.
- **Design values come only from balancing sheets and rosters.** A definition field maps to one column of a balancing table or of a roster, recorded in the module doc's Data section. No tuning literal in code. Technical values, such as a port or a timeout, are set on the asset and listed in the module doc.
- **No behaviour beyond derivation.** A definition may expose computed read-only values; decisions belong to rules.
- **References follow the module graph** ([Module_Architecture §3](Module_Architecture.md#3-dependency-rules)). A reference to a higher module's definition is stored as an ID.
- **A definition reaches code through an installer:** the installer holds the asset in a serialized field and registers it in its scope (`builder.RegisterInstance(_settings)`), and whoever needs it injects it.

---

## 3. Identity and the Definition Catalog

Everything that crosses the network, or is saved, is referred to by ID or by its place in a catalog, never by object reference. In memory a value points at the definition itself where the module graph allows it: a unit at its item.

| Identity | Form | Scope | Used in |
| --- | --- | --- | --- |
| Player | PurrNet `PlayerID` in the shell; a plain `ulong` in rules and in what is sent (`LobbyMember.PlayerId`) | One session, and the same after a rejoin while the player's process lives | The member list, leases |
| Nobody | `PlayerBindings.Nobody` (`ulong.MaxValue`) | — | A lease nobody holds |
| Definition ID | A string, the identity part of the asset name (`IronIngot` from `Item_IronIngot`) | Stable across builds | `ItemDefinition.ItemId`, saves, logs |
| Place in a catalog | A small number, sent in place of the ID | The peers of one session, whose catalogs have the same hash; never saved | A unit on the wire ([Items › Networking](../Inventory/Items.md#networking)) |
| Text | A key such as `session.full`, resolved by `GameTexts.Get` | Stable | Reasons a session gives; rules never hold display text |

**A catalog** holds every definition of one type. The item catalog is the first ([Items › Data](../Inventory/Items.md#data)):

- **Nobody keeps its list by hand.** What writes the definitions writes the catalog.
- **It answers by ID,** and a missing ID is a `false`, never an exception.
- **A catalog that replicated state refers to has a hash,** which is part of the join check ([Network_Architecture §7](Network_Architecture.md#7-session-lifecycle)).

One catalog for every type of definition, with typed lookups, is not built ([Proposal 9](_Architecture_Map.md#waits-for-later-steps)).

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

Two examples. The member list: `LobbyRoster` is the model and `LobbySnapshotMessage` its wire shape. A stack of units has all three: `ItemStack` in memory, the bytes of `ItemStackPacker` on the wire, where an item is its place in the catalog, and `SavedStack` in a file, where it is its ID and a clock is the seconds that are left. The wire shape and the save shape stay two types also where they look alike: each changes for its own reason.

---

## 6. Persistence

Only the host saves. How it is taken, written and read, and the rules for what is saved: [_Core_Module › Saving](../Core/_Core_Module.md#saving). Each module writes its own section, and no module knows that of another. Definitions, `MonoBehaviour`s and PurrNet types are never written into a save.

A machine also keeps its settings, guest or host: `UserSettingsService` writes `UserSettings` as JSON under one `PlayerPrefs` key whenever `Change` is called, and reads it when the application starts ([_Core_Module](../Core/_Core_Module.md#user-settings)).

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
