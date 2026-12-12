---
id: _Core_Module
type: module
module: Core
namespace: Armotheca.Core
status: Draft
---

# Core Module

> **Design:** technical-only (no GDD system) · **Map:** [_Module_Map](../_Module_Map.md) · **Overview:** [Technical Overview](../Technical_Overview.md)

## Scope

Types and helpers referenced by several modules, defined once. Every other module may depend on Core; Core depends on no other module (only on PurrNet and VContainer, for dependency injection).

| Used by | For |
| --- | --- |
| [_Crafting_Module](../Crafting/_Crafting_Module.md), [_Orders_Module](../Orders/_Orders_Module.md) | `ElementType` |
| [Resource_Nodes](../Exploration/Resource_Nodes.md), [Mob_AI](../Exploration/Mob_AI.md) | `DropEntry`, `DropRoller` |
| Every module with host-side timers or tick-driven rules | `IHostClock` |
| [_Interaction_Module](../Interaction/_Interaction_Module.md), [_Crafting_Module](../Crafting/_Crafting_Module.md), [_Processing_Module](../Processing/_Processing_Module.md), [Door_Instances](../Exploration/Door_Instances.md) | `ItemValue`, `ItemPart` |
| [_Progression_Module](../Progression/_Progression_Module.md) ↔ [Door_Instances](../Exploration/Door_Instances.md); [_Orders_Module](../Orders/_Orders_Module.md) ↔ [Realm_Loading](../Exploration/Realm_Loading.md); player prefab ↔ [Door_Instances](../Exploration/Door_Instances.md) | Ports: `IDoorOffer`, `IRequiredMaterialsSource`, `IRealmTraveler` |
| [_Processing_Module](../Processing/_Processing_Module.md), [Door_Instances](../Exploration/Door_Instances.md), [Resource_Nodes](../Exploration/Resource_Nodes.md), [_Networking_Module](../Networking/_Networking_Module.md) | `IPlayerBound`, `PlayerBindings` (leases) |
| Every module with networked components that need services | `AbstractInjectedNetworkBehaviour`: see [Dependency_Injection](Dependency_Injection.md) |

**Topics**
- [Dependency_Injection](Dependency_Injection.md): VContainer scopes, injecting PurrNet-spawned objects, rules.

---

## Architecture

The data / runtime split and the other architecture principles are in [Technical Overview §3](../Technical_Overview.md#3-architecture-principles); Core holds the shared types that follow them.

---

## Shared Types

Types referenced by several modules are defined once:

```csharp
using System;
using System.Collections.Generic;

namespace Armotheca.Core
{
    public enum ElementType
    {
        Physical,
        Fire,
        Frost,
        Lightning,
        Arcane,
        Holy
    }

    [Serializable]
    public struct DropEntry
    {
        public string ItemId;
        [UnityEngine.Range(0f, 1f)] public float Chance;
        public int MinQuantity;
        public int MaxQuantity;
    }

    public static class DropRoller
    {
        public static void Roll(IEnumerable<DropEntry> table, Random rng, List<string> results)
        {
            foreach (var entry in table)
            {
                if (rng.NextDouble() > entry.Chance) continue;
                int qty = rng.Next(entry.MinQuantity, entry.MaxQuantity + 1);
                for (int i = 0; i < qty; i++) results.Add(entry.ItemId);
            }
        }
    }

    /// <summary>Host time for rules and timers. Implemented over PurrNet's TickManager.</summary>
    public interface IHostClock
    {
        uint Tick { get; }
        float TickSeconds { get; }               // duration of one tick
        uint ToTicks(float seconds);
        float ToSeconds(uint ticks);
    }

    public enum ItemCategory : byte { None, Material, Component, Weapon }

    /// <summary>One crafted part: which material, which kind of part, how well it was made.</summary>
    public readonly struct ItemPart : IEquatable<ItemPart>
    {
        public readonly string MaterialId;
        public readonly byte Kind;               // Armotheca.Crafting.ComponentKind
        public readonly byte Quality;            // 1–100

        public ItemPart(string materialId, byte kind, byte quality)
        {
            MaterialId = materialId;
            Kind = kind;
            Quality = quality;
        }

        public bool Equals(ItemPart other) =>
            MaterialId == other.MaterialId && Kind == other.Kind && Quality == other.Quality;
    }

    /// <summary>
    /// An item as data. The same value sits in hands, backpacks, sockets and stations, and inside a WorldItem
    /// when the item lies in the world. Immutable: processing produces a new value.
    /// </summary>
    public readonly struct ItemValue : IEquatable<ItemValue>
    {
        public readonly ItemCategory Category;
        public readonly string ItemId;           // Material: its definition ID. Otherwise null.
        public readonly ItemPart First;          // Component: the part. Weapon: the foundation.
        public readonly ItemPart Second;         // Weapon: the payload.

        private ItemValue(ItemCategory category, string itemId, ItemPart first, ItemPart second)
        {
            Category = category;
            ItemId = itemId;
            First = first;
            Second = second;
        }

        public static ItemValue None => default;
        public static ItemValue Material(string itemId) => new(ItemCategory.Material, itemId, default, default);
        public static ItemValue Component(ItemPart part) => new(ItemCategory.Component, null, part, default);
        public static ItemValue Weapon(ItemPart foundation, ItemPart payload) =>
            new(ItemCategory.Weapon, null, foundation, payload);

        public bool IsNone => Category == ItemCategory.None;

        public bool Equals(ItemValue other) =>
            Category == other.Category && ItemId == other.ItemId && First.Equals(other.First) && Second.Equals(other.Second);
    }

    // ---- Ports: declared here so two modules can cooperate without referencing each other ----

    /// <summary>What Progression needs to sell a door. Implemented by Exploration's DoorDefinition.</summary>
    public interface IDoorOffer
    {
        string DoorId { get; }
        int RequiredTier { get; }
        int GoldPrice { get; }
        bool OwnedAtStart { get; }
    }

    /// <summary>Materials required by active letters. Implemented by Orders, read by Exploration.</summary>
    public interface IRequiredMaterialsSource
    {
        void CollectRequiredMaterialIds(ISet<string> results);
    }

    /// <summary>A character that can be moved between the workshop and a realm. Implemented on the player prefab.</summary>
    public interface IRealmTraveler
    {
        ulong PlayerId { get; }
        void TeleportTo(UnityEngine.Vector3 position, UnityEngine.Quaternion rotation);
    }

    // ---- Leases: what the host holds for a player is released when that player leaves ----

    /// <summary>
    /// A host-side object that holds something for a player: a work lock, a helper slot, a membership.
    /// ReleasePlayer must be safe to call for a player who holds nothing here.
    /// </summary>
    public interface IPlayerBound
    {
        void ReleasePlayer(ulong playerId);
    }

    /// <summary>
    /// Every IPlayerBound that is alive on the host. A session service: owners register while they exist,
    /// and LeaseReleaser (Networking) calls ReleaseAll once when a player leaves.
    /// </summary>
    public sealed class PlayerBindings
    {
        private readonly List<IPlayerBound> _owners = new();

        public void Register(IPlayerBound owner) => _owners.Add(owner);
        public void Unregister(IPlayerBound owner) => _owners.Remove(owner);

        public void ReleaseAll(ulong playerId)
        {
            for (int i = _owners.Count - 1; i >= 0; i--) _owners[i].ReleasePlayer(playerId);
        }
    }
}
```

- Drop rolls take an explicit `System.Random` seeded by the host so results are deterministic and reproducible in tests.
- Rules never read a clock. A component reads `IHostClock.Tick` and passes it to the rule; durations in definitions are seconds and are converted once with `ToTicks`.
- Host-side components in the reference code expose `HostTick(uint tick)`. In production it is called from PurrNet's tick callback, on the host only, while the component has work to do.
- A host-side lock or membership is a lease: its owner implements `IPlayerBound`, and `AbstractInjectedNetworkBehaviour` registers it with `PlayerBindings` while it is spawned, so one call releases everything a leaving player held ([Network_Architecture §7](../Architectures/Network_Architecture.md#7-session-lifecycle)).
- `ItemPart.Kind` is a `byte` so Core does not depend on Crafting; `Armotheca.Crafting.WeaponComponentData` is the typed view of a part.
