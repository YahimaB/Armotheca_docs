---
id: _Core_Module
type: module
module: Core
namespace: Armotheca.Core
status: Draft
---

# Core Module

> **Design:** technical-only (no GDD system) · **Map:** [_Module_Map](../_Module_Map.md) · **Overview:** [Technical Overview](../Technical_Overview.md)

**Contents:** [Scope](#scope) · [Shared Types](#shared-types) · [Items and Materials](#items-and-materials)

## Scope

Types and helpers referenced by several modules, defined once. Every other module may depend on Core; Core depends on no other module.

| Used by | For |
| --- | --- |
| [_Crafting_Module](../Crafting/_Crafting_Module.md), [_Orders_Module](../Orders/_Orders_Module.md) | `ElementType` |
| [Resource_Nodes](../Exploration/Resource_Nodes.md), [Mob_AI](../Exploration/Mob_AI.md) | `DropEntry`, `DropRoller` |
| Every module with host-side timers or tick-driven rules | `IHostClock` |
| [_Inventory_Module](../Inventory/_Inventory_Module.md), [_Interaction_Module](../Interaction/_Interaction_Module.md), [_Crafting_Module](../Crafting/_Crafting_Module.md), [_Processing_Module](../Processing/_Processing_Module.md), [_Automation_Module](../Automation/_Automation_Module.md), [Door_Instances](../Exploration/Door_Instances.md) | `ItemValue`, `ItemPart`, `ModifierMark`; `ItemDefinition`, `ItemCatalog` ([Items and Materials](#items-and-materials)) |
| [_Progression_Module](../Progression/_Progression_Module.md) ↔ [Door_Instances](../Exploration/Door_Instances.md); [_Orders_Module](../Orders/_Orders_Module.md) ↔ [Realm_Loading](../Exploration/Realm_Loading.md); player prefab ↔ [Door_Instances](../Exploration/Door_Instances.md) | Ports: `IDoorOffer`, `IRequiredMaterialsSource`, `IRealmTraveler` |
| [_Processing_Module](../Processing/_Processing_Module.md), [Door_Instances](../Exploration/Door_Instances.md), [Resource_Nodes](../Exploration/Resource_Nodes.md), [_Networking_Module](../Networking/_Networking_Module.md) | `IPlayerBound`, `PlayerBindings` (leases) |
| Every module with networked components that need services | `AbstractInjectedNetworkBehaviour`: see [Dependency_Injection](Dependency_Injection.md) |

**Topics**
- [Dependency_Injection](Dependency_Injection.md): VContainer scopes, injecting PurrNet-spawned objects, rules.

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

    // ItemCategory, ItemPart and ItemValue: Items and Materials, below.

    // ---- Ports: declared here so two modules can cooperate without referencing each other ----

    /// <summary>What Progression needs to sell a door. Implemented by Exploration's DoorDefinition.</summary>
    public interface IDoorOffer
    {
        string DoorId { get; }
        int RequiredTier { get; }      // the tier of the technology tree that must be open
        string RequiredId { get; }     // a research that must be done, or another offer that must be owned; empty for none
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

- Host-side components in the reference code expose `HostTick(uint tick)`. In production it is called from PurrNet's tick callback, on the host only, while the component has work to do.
- What `IPlayerBound` and `PlayerBindings` are for: [Network_Architecture §7](../Architectures/Network_Architecture.md#7-session-lifecycle).
- `ItemPart.Kind` is a `byte` so Core does not depend on Crafting; `Armotheca.Crafting.WeaponComponentData` is the typed view of a part.

---

## Items and Materials

Design: [M_Item](../../GDD/02_Systems/Inventory/M_Item.md) and [M_Item_Conditions](../../GDD/02_Systems/Inventory/M_Item_Conditions.md). Core keeps what an item is as data: the value of a unit, the enums it is made of, and the definitions and the catalog that say what an ID means. They live in Core because modules without an inventory read them too. What happens to a unit is the [_Inventory_Module](../Inventory/_Inventory_Module.md): the rules of conditions and clocks, the inventories a unit is in, and the service that ends its clock.

**Key statements**
- A unit is one immutable value, `ItemValue`. A unit of a material is a **substance ID** plus a **set of conditions** plus **one clock**; everything else is looked up.
- **Forms.** Glowing Ingot, Blessed Steel or Moonwater are not substances of their own. They are named pairs of a substance and its conditions (Iron Ingot + Hot). Each has an `ItemDefinition` that names its `SubstanceId` and `Conditions`, and `ItemCatalog.FormOf` finds it for a unit. A pair without a form of its own (hot Star-steel) is shown as condition + substance.
- **One clock.** `ClockEndsAt` is an absolute host tick, 0 for "does not run". Which of the unit's properties it ends follows from the unit itself ([table](#what-a-clock-ends)), so no second field is needed. This works because the design allows only one timed thing per material.
- **The rules are not Core's.** `MaterialRules`, which creates, matches, conditions and settles units, belongs to the Inventory module ([Conditions and Clocks](../Inventory/_Inventory_Module.md#conditions-and-clocks)). So does `InventoryClock`, which notices that a clock has run out.
- **Core does not know where a unit is.** Which inventory, slot group and slot it is in is known by the Inventory module alone ([Inventories](../Inventory/_Inventory_Module.md#inventories)).
- **The stock** of a Turned Shaft is `StockId` on the value. A component carries its stock as `ItemPart.StockId`.
- `ModifierMark` counts the expeditions a treatment has **used**, not those it has left: the timber that sets its life is known only once the component is part of a weapon.

**Key decisions**
- A stand lays a condition on any substance that can hold it and the ember stand heats four metals, so conditions have to be data on the unit and not part of an ID.
- Values are compared, replicated and stored everywhere, so they stay flat and small. IDs are strings as in the rest of the build; the 16-bit wire ID of [Data_Architecture §3](../Architectures/Data_Architecture.md#3-identity-and-the-definition-catalog) can replace them later in one place.

**Rejected**
- **One item ID per named material:** heating, freezing and sealing would each need an ID per substance, and a sealed or thawing copy of every one of them.
- **A list of conditions with a timer each:** variable length on the wire and in every comparison, for a case the design excludes.

### What a clock ends

| The unit | When its clock ends |
| --- | --- |
| Volatile, beside a lit fire | It bursts |
| Hot, Cold or Charged, not sealed | Loses that condition. A frozen liquid is a liquid again; if it lies on the floor, it is gone |
| Pure, beside something Tainted or a holder | Loses Pure. Frozen Moonwater is safe: its clock is already running for the ice |
| A paste or a molten metal | Gains `Set`: a lump, moved like a solid |
| A wisp or an ember | Gone |

### Code

**Status**
- `MaterialRules` and `ClockOutcome` are still shown here. In the design they are in `Armotheca.Inventory`.
- `MaterialRules.Start` here is `StartClock` in the design, and `ClearClock` stops a clock where the code here calls `WithClock(0)`.
- `MaterialRules.FitsBackpack` is gone from the design: a backpack takes any unit.
- `ItemCategory` lacks three kinds of the design: helper, letter and catalyst ([Items and Units](../Inventory/_Inventory_Module.md#items-and-units)).
- The comment on `ItemValue` names hands, trays and stores. In the design a unit is always in one inventory, and a `WorldItem` holds a unit of a `SceneInventory`.
- The comment on `MaterialSettings` names the wrong sheet: its values come from [Inventory › Clocks](../../GDD/06_Balancing/Inventory.md#clocks). The sweep time and the burst values, which the design adds to it, are missing.

```csharp
using System;
using System.Collections.Generic;
using UnityEngine;

namespace Armotheca.Core
{
    public enum ItemCategory : byte { None, Material, Component, Weapon }

    /// <summary>What a material is. Decides how it is carried, linked and stored.</summary>
    public enum MatterState : byte { Solid, Flame, Paste, Molten, Powder, Liquid, Essence, Vapour }

    /// <summary>What a material has on top of its state. Replicated and saved: append, never reorder.</summary>
    [Flags]
    public enum MaterialConditions : ushort
    {
        None = 0,
        Hot = 1 << 0,
        Bound = 1 << 1,
        Volatile = 1 << 2,
        Pure = 1 << 3,
        Tainted = 1 << 4,
        Cursed = 1 << 5,
        Charged = 1 << 6,
        Attuned = 1 << 7,
        Blessed = 1 << 8,
        Cold = 1 << 9,
        Sealed = 1 << 10,
        Living = 1 << 11,
        Aged = 1 << 12,
        Spent = 1 << 13,
        Set = 1 << 14       // not a condition of the design: a paste or a melt that has gone hard
    }

    /// <summary>One modifier on a component. Three bytes.</summary>
    public readonly struct ModifierMark : IEquatable<ModifierMark>
    {
        public readonly byte Id;           // Armotheca.Crafting.ModifierId; 0 is none
        public readonly byte Used;         // expeditions a treatment has been on
        public readonly byte Expedition;   // number of the last one that counted, so that re-entering does not count twice

        public ModifierMark(byte id, byte used = 0, byte expedition = 0)
        {
            Id = id;
            Used = used;
            Expedition = expedition;
        }

        public bool IsNone => Id == 0;
        public bool Equals(ModifierMark other) => Id == other.Id && Used == other.Used && Expedition == other.Expedition;
    }

    /// <summary>One crafted part: its stock, its kind, how well it was made and at most two modifiers.</summary>
    public readonly struct ItemPart : IEquatable<ItemPart>
    {
        public readonly string StockId;          // item ID of the metal, essence or timber: "StarSteel", "Ebony"
        public readonly byte Kind;               // Armotheca.Crafting.ComponentKind
        public readonly byte Quality;            // 1-100
        public readonly ModifierMark First;
        public readonly ModifierMark Second;

        public ItemPart(string stockId, byte kind, byte quality, ModifierMark first = default, ModifierMark second = default)
        {
            StockId = stockId;
            Kind = kind;
            Quality = quality;
            First = first;
            Second = second;
        }

        public bool Equals(ItemPart other) => StockId == other.StockId && Kind == other.Kind && Quality == other.Quality
                                              && First.Equals(other.First) && Second.Equals(other.Second);
    }

    /// <summary>
    /// An item as data. The same value sits in hands, backpacks, trays, stations and stores, and inside a WorldItem
    /// when the item lies in the world. Immutable: processing produces a new value.
    /// </summary>
    public readonly struct ItemValue : IEquatable<ItemValue>
    {
        public readonly ItemCategory Category;
        public readonly string ItemId;                   // Material: the substance, never a form. Otherwise null.
        public readonly string StockId;                  // Material made from a choice of stock (Turned Shaft). Otherwise null.
        public readonly MaterialConditions Conditions;   // Material
        public readonly uint ClockEndsAt;                // Material: host tick; 0 while no clock runs
        public readonly ItemPart First;                  // Component: the part. Weapon: the foundation.
        public readonly ItemPart Second;                 // Weapon: the payload.

        private ItemValue(ItemCategory category, string itemId, string stockId, MaterialConditions conditions, uint clockEndsAt,
                          ItemPart first, ItemPart second)
        {
            Category = category;
            ItemId = itemId;
            StockId = stockId;
            Conditions = conditions;
            ClockEndsAt = clockEndsAt;
            First = first;
            Second = second;
        }

        public static ItemValue None => default;

        public static ItemValue Material(string itemId, string stockId = null,
                                         MaterialConditions conditions = MaterialConditions.None, uint clockEndsAt = 0) =>
            new(ItemCategory.Material, itemId, stockId, conditions, clockEndsAt, default, default);

        public static ItemValue Component(ItemPart part) =>
            new(ItemCategory.Component, null, null, default, 0, part, default);

        public static ItemValue Weapon(ItemPart foundation, ItemPart payload) =>
            new(ItemCategory.Weapon, null, null, default, 0, foundation, payload);

        public bool IsNone => Category == ItemCategory.None;
        public bool Has(MaterialConditions conditions) => (Conditions & conditions) == conditions;
        public ItemValue With(MaterialConditions conditions) => new(Category, ItemId, StockId, conditions, ClockEndsAt, First, Second);
        public ItemValue WithClock(uint endsAt) => new(Category, ItemId, StockId, Conditions, endsAt, First, Second);

        /// <summary>The same thing, whatever its clock says. Stores and routes compare with this one.</summary>
        public bool IsSameKind(in ItemValue other) => WithClock(0).Equals(other.WithClock(0));

        public bool Equals(ItemValue other) =>
            Category == other.Category && ItemId == other.ItemId && StockId == other.StockId && Conditions == other.Conditions
            && ClockEndsAt == other.ClockEndsAt && First.Equals(other.First) && Second.Equals(other.Second);
    }

    /// <summary>A raw, a leftover, a made substance, or a named form of one (Glowing Ingot = IronIngot + Hot).</summary>
    [CreateAssetMenu(menuName = "Armotheca/Core/Item")]
    public class ItemDefinition : ScriptableObject
    {
        [field: SerializeField] public string ItemId { get; private set; }               // "CastSteel", "GlowingIngot"
        [field: SerializeField] public string SubstanceId { get; private set; }          // a form: the substance it is a form of. Empty otherwise
        [field: SerializeField] public MaterialConditions Conditions { get; private set; } // a form: what makes it one. A substance: what it always has (Blasting Powder: Volatile)
        [field: SerializeField] public MatterState State { get; private set; }
        [field: SerializeField] public int Tier { get; private set; }
        [field: SerializeField] public bool IsRawResource { get; private set; }          // lies on shelves, counted
        [field: SerializeField] public bool IsHolder { get; private set; }               // holds an essence or a charge: spoils what is Pure beside it
        [field: SerializeField] public Color Color { get; private set; }
        [field: SerializeField] public ItemShape Shape { get; private set; }

        public bool IsForm => !string.IsNullOrEmpty(SubstanceId);
        public string NameKey => "item." + ItemId;
    }

    /// <summary>Processing > Clocks, in seconds. One asset.</summary>
    [CreateAssetMenu(menuName = "Armotheca/Core/Material Settings")]
    public class MaterialSettings : ScriptableObject
    {
        [field: SerializeField] public float HotSeconds { get; private set; }
        [field: SerializeField] public float ColdSeconds { get; private set; }
        [field: SerializeField] public float ChargedSeconds { get; private set; }
        [field: SerializeField] public float PasteSetsSeconds { get; private set; }
        [field: SerializeField] public float MoltenSetsSeconds { get; private set; }
        [field: SerializeField] public float WispSeconds { get; private set; }
        [field: SerializeField] public float EmberSeconds { get; private set; }
        [field: SerializeField] public float NeighbourSeconds { get; private set; }
    }

    public enum ClockOutcome : byte { Changed, Gone, Burst }

    /// <summary>Everything a material does by itself. Pure; ItemCatalog holds the definitions.</summary>
    public static class MaterialRules
    {
        private static readonly (MaterialConditions A, MaterialConditions B)[] Excluding =
        {
            (MaterialConditions.Hot, MaterialConditions.Cold), (MaterialConditions.Pure, MaterialConditions.Tainted),
            (MaterialConditions.Blessed, MaterialConditions.Cursed), (MaterialConditions.Charged, MaterialConditions.Spent),
        };

        private const MaterialConditions Fading = MaterialConditions.Hot | MaterialConditions.Cold | MaterialConditions.Charged;

        /// <summary>A fresh unit of a substance or a form, without a clock: it still lies where it was made.</summary>
        public static ItemValue Create(ItemDefinition made, string stockId = null) =>
            ItemValue.Material(made.IsForm ? made.SubstanceId : made.ItemId, stockId, made.Conditions);

        /// <summary>Lays conditions on an item; what they exclude goes. The clock is stopped.</summary>
        public static ItemValue Lay(in ItemValue item, MaterialConditions laid)
        {
            MaterialConditions result = item.Conditions;
            foreach (var (a, b) in Excluding)
            {
                if ((laid & a) != 0) result &= ~b;
                if ((laid & b) != 0) result &= ~a;
            }
            return item.With(result | laid).WithClock(0);
        }

        /// <summary>The state it is moved in. A lump and a frozen liquid are solids.</summary>
        public static MatterState StateOf(in ItemValue item, ItemCatalog catalog)
        {
            if (item.Category != ItemCategory.Material || item.Has(MaterialConditions.Set)) return MatterState.Solid;
            MatterState state = catalog.FormOf(item).State;
            return state == MatterState.Liquid && item.Has(MaterialConditions.Cold) ? MatterState.Solid : state;
        }

        public static bool FitsBackpack(in ItemValue item, ItemCatalog catalog) => StateOf(item, catalog) == MatterState.Solid;

        /// <summary>Exactly these conditions. Sealed never gets in the way and is only asked for where it is named.</summary>
        public static bool Matches(in ItemValue item, string itemId, MaterialConditions needed)
        {
            const MaterialConditions seal = MaterialConditions.Sealed;
            return item.Category == ItemCategory.Material && item.ItemId == itemId
                   && (item.Conditions | seal) == (needed | seal) && ((needed & seal) == 0 || item.Has(seal));
        }

        public static bool CanFade(in ItemValue item, ItemCatalog catalog) => SecondsToLive(item, catalog) > 0f;

        /// <summary>Taken away from where it was made: its clock starts, if it has one and is not sealed.</summary>
        public static ItemValue Start(in ItemValue item, ItemCatalog catalog, IHostClock clock)
        {
            float seconds = SecondsToLive(item, catalog);
            if (item.ClockEndsAt != 0) return seconds > 0f ? item : item.WithClock(0);   // a clock it does not have by itself came from a neighbour
            return seconds > 0f ? item.WithClock(clock.Tick + clock.ToTicks(seconds)) : item;
        }

        /// <summary>The clock has run out. What is left of the item.</summary>
        public static ClockOutcome Settle(in ItemValue item, ItemCatalog catalog, out ItemValue rest)
        {
            rest = ItemValue.None;
            if (item.Has(MaterialConditions.Volatile)) return ClockOutcome.Burst;

            // A neighbour only starts a clock where none runs, so a fading condition owns the clock unless it is sealed.
            bool isFading = !item.Has(MaterialConditions.Sealed) && (item.Conditions & Fading) != 0;
            MaterialConditions ending = item.Conditions & (isFading ? Fading : MaterialConditions.Pure);
            if (ending != 0)
            {
                rest = item.With(item.Conditions & ~ending).WithClock(0);
                return ClockOutcome.Changed;
            }

            if (StateOf(item, catalog) is not (MatterState.Paste or MatterState.Molten)) return ClockOutcome.Gone;   // wisp, ember
            rest = item.With(item.Conditions | MaterialConditions.Set).WithClock(0);
            return ClockOutcome.Changed;
        }

        private static float SecondsToLive(in ItemValue item, ItemCatalog catalog)
        {
            if (item.Category != ItemCategory.Material || item.Has(MaterialConditions.Sealed)) return 0f;
            MaterialSettings settings = catalog.Settings;
            if (item.Has(MaterialConditions.Hot)) return settings.HotSeconds;
            if (item.Has(MaterialConditions.Cold)) return settings.ColdSeconds;
            if (item.Has(MaterialConditions.Charged)) return settings.ChargedSeconds;
            return StateOf(item, catalog) switch
            {
                MatterState.Paste => settings.PasteSetsSeconds,
                MatterState.Molten => settings.MoltenSetsSeconds,
                MatterState.Vapour => settings.WispSeconds,
                MatterState.Flame => settings.EmberSeconds,
                _ => 0f,
            };
        }
    }
}
```

- `ItemCatalog` gains `Settings`, a dictionary built on first use instead of the linear search of the build, and `FormOf(item)`: of the forms of its substance whose conditions the item all has, the one with the most, else the substance's own definition. So Cold + Sealed is a Warded Shard and not a Frozen one, and a tainted or frozen Aged Vitriol is still Aged Vitriol. It never returns null for an item the game made.
- `ItemCatalog.IsRawResource(item)` asks the form, not the ID: Aged Vitriol has the ID of the raw Sap and is no raw. A shelf counts by ID and would turn it back into Sap.
- In the build all value types implement PurrNet's `IPackedAuto`. `ItemPart.StockId` is the field `MaterialId` of the build, renamed; both hold strings, but the values change (`Iron` becomes `IronIngot`), see [Tech_Tree_Data › IDs](../Processing/Tech_Tree_Data.md#ids).
- `ItemRecord` is the serializable mirror of `ItemValue` for save files, because `JsonUtility` skips readonly fields: `ItemRecord.From(item)` and `ToItem()`. It writes no clock, and modifiers by name; for those names it lies in Crafting, beside `ModifierId`.
- A neighbour rule ([_Automation_Module](../Automation/_Automation_Module.md#neighbours)) sets and clears the clock of a Pure or Volatile unit with `WithClock`; `Settle` then does the right thing without knowing why. `InventoryTransfer` starts the clock anew when the unit is taken from there, and that clears such a clock.

### Testing Notes

- EditMode: every pair of [M_Item_Conditions › Exclusions](../../GDD/02_Systems/Inventory/M_Item_Conditions.md#exclusions) excludes both ways; a sealed item never gets a clock; `Settle` of every fading form gives the substance; a lump and a frozen liquid are solids; `FormOf` finds every form of the tree from a unit made by `Create`.
