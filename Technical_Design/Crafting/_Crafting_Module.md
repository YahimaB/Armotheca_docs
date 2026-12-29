---
id: _Crafting_Module
type: module
module: Crafting
namespace: Armotheca.Crafting
status: Draft
---

# Crafting Module

> **Design:** [_Crafting_System](../../GDD/02_Systems/Crafting/_Crafting_System.md) · **Map:** [_Module_Map](../_Module_Map.md) · **Overview:** [Technical Overview](../Technical_Overview.md)

**Contents:** [Scope](#scope) · [Technical Specifications](#technical-specifications) · [Modifiers](#modifiers) · [Architecture & Implementation Approaches](#architecture--implementation-approaches) · [Networking](#networking) · [Data](#data) · [Events](#events) · [Unity C# Reference Code](#unity-c-reference-code) · [Testing Notes](#testing-notes)

## Scope

| GDD doc | Implemented in |
| --- | --- |
| [M_Assembly](../../GDD/02_Systems/Crafting/M_Assembly.md) | [Category Resolution](#category-resolution); `WeaponAssembler`, `AssemblyBench` |
| [M_Quality](../../GDD/02_Systems/Crafting/M_Quality.md) | [Weapon Stat Model](#weapon-stat-model-locked); tier bands in [Data](#data) |
| [M_Weapon_Naming](../../GDD/02_Systems/Crafting/M_Weapon_Naming.md) | [Unity C# Reference Code](#unity-c-reference-code) — `AssembledWeapon` name |
| [E_Assembly_Bench](../../GDD/03_Entities/Props/Workstations/E_Assembly_Bench/E_Assembly_Bench.md) | [Architecture](#architecture--implementation-approaches) — `AssemblyBench` |
| Components ([E_Blade](../../GDD/03_Entities/Items/Components/E_Blade/E_Blade.md), [E_Core](../../GDD/03_Entities/Items/Components/E_Core/E_Core.md), [E_Hilt](../../GDD/03_Entities/Items/Components/E_Hilt/E_Hilt.md), [E_Short_Shaft](../../GDD/03_Entities/Items/Components/E_Short_Shaft/E_Short_Shaft.md), [E_Long_Shaft](../../GDD/03_Entities/Items/Components/E_Long_Shaft/E_Long_Shaft.md)) | `WeaponComponentData` |
| Weapons ([E_Sword](../../GDD/03_Entities/Items/Weapons/E_Sword/E_Sword.md), [E_Wand](../../GDD/03_Entities/Items/Weapons/E_Wand/E_Wand.md), [E_Staff](../../GDD/03_Entities/Items/Weapons/E_Staff/E_Staff.md)) | `AssembledWeapon` |
| [UI_Assembly_Bench](../../GDD/05_UI/World/UI_Assembly_Bench.md) | Events below; view in [_UI_Module › Assembly Bench](../UI/_UI_Module.md#assembly-bench) |
| [M_Weapon_Modifiers](../../GDD/02_Systems/Crafting/M_Weapon_Modifiers.md) | [Modifiers](#modifiers): what a component and a weapon carry, fitting, treatment life. Working them in: [_Processing_Module › Stations](../Processing/_Processing_Module.md#stations). What they do in a fight: [_Combat_Module › Modifier Pipeline](../Combat/_Combat_Module.md#modifier-pipeline) |

---

## Technical Specifications

### Weapon Stat Model (Locked)

The two stats and their ranges are locked in [M_Quality](../../GDD/02_Systems/Crafting/M_Quality.md). Adding a stat requires a design revision of the GDD first, then of this model.

| Field | Type | Source |
|---|---|---|
| `Quality` | `int` | Average of both parts; a half rounds up |
| `BaseDamage` | `int` | Base damage of the payload's stock |

What a weapon carries beyond them is not a stat: up to four modifiers, two per component ([Modifiers](#modifiers)), and the treatment life its foundation's stock gives.

### Category Resolution

The valid pairs are in [M_Assembly](../../GDD/02_Systems/Crafting/M_Assembly.md#rules). Each pair is one `WeaponTypeDefinition` asset; a pair without one is incompatible. So is a pair whose components carry a modifier of the same group.

---

## Modifiers

- **Identity here, effect in Combat.** `ModifierDefinition` (Crafting) says what a modifier is: ID, group, tier, ★, materials, Element. `AttackModifierDefinition` (Combat) says what it does. Both are generated from the same row ([Tech_Tree_Data](../Processing/Tech_Tree_Data.md)).
- **`ModifierId` is an enum of bytes** in the order of the tree, 1 to 24, 0 for none. On the wire it is one byte inside `ModifierMark`; in save files its name.
- **Fitting** (`ModifierRules.Fit`): the workpiece is a component, or a weapon whose component of the station's kind is meant. The new mark replaces the one of its group wherever that sits; then it goes into the meant component. If that one holds two others, fitting is refused beforehand (`CanFit`).
- **At the Carving Spindle** the station's kinds are Hilt, Short Shaft and Long Shaft, at the Rune Anvil Blade, at the Spirit Stand Core, so a weapon always has exactly one component that is meant.
- **Treatment life.** A mark counts expeditions **used**. Its life is the `TreatmentLife` of the foundation's stock, so it is known only on a weapon; on a loose component a treatment is always new.
- **Counting** (`TreatmentRules.Enter`, called by Exploration when a weapon comes into a weapon slot in a realm, [Door_Instances › Counting Treatments](../Exploration/Door_Instances.md#counting-treatments)):
  1. A treatment whose last expedition is over (`Used >= life`, and another expedition number) is removed.
  2. Every other treatment whose `Expedition` is not the current number gets `Used + 1` and that number.
- **In a realm every mark on the weapon works.** In the workshop a treatment with `Used >= life` is spent: the UI strikes it through, letters and the Armoury do not count it, a new one replaces it. `AssembledWeapon.Has(id)` and `Element` answer for the workshop.
- **Expedition numbers** are a counter of the session host, one per opened realm, 1 to 255 and round again. A treatment would have to rest for 255 expeditions to be mistaken.

---

## Architecture & Implementation Approaches

### Selected: Approach C — Weapon types as data and a normalized component value

**Key statements**
- Definitions hold the static data. A crafted part is a readonly value of stock, kind, quality and two modifier marks; base damage, treatment life and display name are read from the `StockDefinition` when needed.
- `StockDefinition` is the build's `ComponentMaterialDefinition`, renamed to the design's word and without an Element.
- `WeaponTypeDefinition` (SO) declares one weapon category, so a new category is data.
- `WeaponAssembler` is pure: it finds the weapon type for the two kinds and builds an immutable `AssembledWeapon`, or returns a reason code that the UI turns into text.
- Tier bands and the skipped-mini-game baseline are fields of `CraftingSettings`, filled from the balancing sheets.
- **The bench owns a `WorkstationInventory`** of the [Inventory module](../Inventory/_Inventory_Module.md#inventories), without fuel slots: `InputSlots` with one slot for each part, and `OutputSlots` with one slot for the finished weapon.
- **Each socket is a slot.** The filter of the input slots takes a foundation in one slot and a payload in the other, by component kind.
- **Each socket is a target of its own.** A press at an empty one gives the first fitting part from the backpack; a press at a filled one takes the part into the backpack.
- **The output takes nothing from a player.** Only the bench puts a weapon there, and a press takes it into the backpack.
- **The mallet is a target without items,** so a press strikes it. The strike is refused while the parts make no weapon or a weapon still lies in the output.
- **Two parts that make no weapon are rejected by the bench,** not by the filter. When the second part arrives, `AssemblyBench` asks `WeaponAssembler` and sends that part back through `InventoryTransfer`: into the backpack of the player who gave it, or into the `SceneInventory` of the room if the backpack is full.
- `AssemblyBench` itself only decides whether two parts fit and when to assemble.

**Key decisions**
- Static data must stay separate from runtime values, and assembly rules must be testable without a scene.
- Design values must come from balancing sheets, not from constants in code.
- A replicated component must be as small as possible and can never disagree with its definition.
- Player-facing text must not be produced by rules.
- A filter answers for one unit and one slot. Whether two parts belong together is a rule of weapons, and the player has to see the pair being rejected, so the bench checks it after the move.

### Rejected

- **Approach A — Material definitions and pure assembly, categories in code:** a new weapon category edits a `switch` and two enums, and components copy values that the material already has.
- **Approach B — Prefab per weapon:** combinations explode, and a prefab cannot carry the quality of one crafted weapon.

---

## Networking

- The bench's inventory and assembly are host-authoritative, and the slots replicate with the Inventory module. Clients give, take and strike with a press at a socket, the output or the mallet ([_Interaction_Module › Networking](../Interaction/_Interaction_Module.md#networking)).
- A weapon is replicated as its two parts with their marks (`ItemValue`); type, quality, base damage, Element and life are recomputed on each client.
- A treatment that is counted or removed is a new `ItemValue` in the weapon slot, written by the host.

---

## Data

| Definition (SO) | Field | Supplied by |
| --- | --- | --- |
| `StockDefinition` | `BaseDamage` | [Crafting › Payload Damage](../../GDD/06_Balancing/Crafting.md#payload-damage) |
| `StockDefinition` | `TreatmentLife` | [Crafting › Foundation Timber](../../GDD/06_Balancing/Crafting.md#foundation-timber) |
| `ModifierDefinition` | group, tier, ★, materials, Element | [M_Weapon_Modifiers](../../GDD/02_Systems/Crafting/M_Weapon_Modifiers.md#rules) |
| `CraftingSettings` | tier bands | [Crafting › Quality Tiers](../../GDD/06_Balancing/Crafting.md#quality-tiers) |
| `CraftingSettings` | `Baseline` | [Processing › Accessibility](../../GDD/06_Balancing/Processing.md#accessibility) |
| `WeaponTypeDefinition` | foundation kind, payload kind → weapon type | [Category Resolution](#category-resolution) |
| `SlotGroupDefinition` of the bench's input slots and of its output slots | slot count, filter by component kind | [M_Assembly](../../GDD/02_Systems/Crafting/M_Assembly.md#rules) |
| `AssemblyBench` | locking animation | [Crafting › Assembly](../../GDD/06_Balancing/Crafting.md#assembly) |

---

## Events

| Event | Raised when | Consumed by |
| --- | --- | --- |
| `OnPreviewChanged` | Both sockets hold compatible parts | Bench preview hologram |
| `OnWeaponAssembled` | The mallet locks a weapon | Output riser, audio, VFX |

---

## Unity C# Reference Code

**Status**
- `AssemblyBench` still composes three `ItemSocket`s. In the design it has one `WorkstationInventory`, with input slots for the parts and an output slot for the finished weapon.
- `GetOptions` asks for the hands (`HandsFree`, `Hands`) and offers place, strike and take at one target. In the design each socket, the output and the mallet are targets of their own, and the unit comes from the backpack.
- `CheckPlace` refuses a part that makes no weapon with the other one before it is placed. In the design the part goes in and the bench sends it back.
- `TakeBack` takes the payload first, then the foundation. In the design a press at a socket takes the part in that socket.

### Data and Rules

```csharp
using System;
using System.Collections.Generic;
using UnityEngine;
using Armotheca.Core;

namespace Armotheca.Crafting
{
    public enum WeaponType { Sword, Wand, Staff }

    /// <summary>Replicated and saved. The unfinished kinds of the cut pipelines (10-13) are gone.</summary>
    public enum ComponentKind : byte { Hilt = 0, Blade = 1, ShortShaft = 2, LongShaft = 3, Core = 4 }

    public enum QualityTier { Crude, Standard, Masterwork, Flawless }

    public enum AssemblyError : byte { None, MissingPart, IncompatibleParts, SameGroup, UnknownStock }

    public enum ModifierGroup : byte { Basic, Shape, Element, Action }

    /// <summary>In the order of the tree. Replicated: append, never reorder.</summary>
    public enum ModifierId : byte
    {
        None,
        Heavy, Pierce, Long,            // I
        Swift, Impact, Forked,          // II
        Keen, Burn, Burst,              // III
        Ring, Hard, Hex,                // IV
        Shock, Seeking, Slayer,         // V
        Chain, Focused, Quell,          // VI
        Broad, Echo, Chill,             // VII
        Layered, Hunger, Sunder         // VIII
    }

    /// <summary>What a component can be made from, and the one constant that gives.</summary>
    [CreateAssetMenu(menuName = "Armotheca/Crafting/Stock")]
    public class StockDefinition : ScriptableObject
    {
        [SerializeField] private List<ComponentKind> _kinds = new();
        [SerializeField] private List<string> _rawIds = new();
        [SerializeField] private List<string> _researchIds = new();

        [field: SerializeField] public string StockId { get; private set; }             // the item ID: "StarSteel", "Ebony"
        // Tier and colour are those of the item with this ID.
        [field: SerializeField, Min(0)] public int BaseDamage { get; private set; }      // Blade and Core
        [field: SerializeField, Min(0)] public int TreatmentLife { get; private set; }   // Hilt and shafts

        public IReadOnlyList<ComponentKind> Kinds => _kinds;

        // Worked out by the generator from the recipes: what the whole chain needs. Letters ask only for what the team can make.
        public IReadOnlyList<string> RawIds => _rawIds;
        public IReadOnlyList<string> ResearchIds => _researchIds;     // stations
        public string NameKey => "stock." + StockId;
    }

    [CreateAssetMenu(menuName = "Armotheca/Crafting/Modifier")]
    public class ModifierDefinition : ScriptableObject
    {
        [SerializeField] private List<ItemDefinition> _materials = new();   // one unit of each
        [SerializeField] private List<string> _rawIds = new();               // as for a stock
        [SerializeField] private List<string> _researchIds = new();          // stations of its chain, and the modifier itself

        [field: SerializeField] public ModifierId Id { get; private set; }
        [field: SerializeField] public ModifierGroup Group { get; private set; }
        [field: SerializeField] public int Tier { get; private set; }
        [field: SerializeField] public bool IsStarred { get; private set; }
        [field: SerializeField] public ElementType Element { get; private set; }   // group Element only

        public IReadOnlyList<ItemDefinition> Materials => _materials;
        public IReadOnlyList<string> RawIds => _rawIds;
        public IReadOnlyList<string> ResearchIds => _researchIds;
        public bool IsTreatment => Group is ModifierGroup.Element or ModifierGroup.Action;
        public string NameKey => "modifier." + Id;
    }

    /// <summary>One weapon category: which foundation and payload make which weapon (the Category Resolution table).</summary>
    [CreateAssetMenu(menuName = "Armotheca/Crafting/Weapon Type")]
    public class WeaponTypeDefinition : ScriptableObject
    {
        [field: SerializeField] public WeaponType Type { get; private set; }
        [field: SerializeField] public ComponentKind Foundation { get; private set; }
        [field: SerializeField] public ComponentKind Payload { get; private set; }
    }

    /// <summary>Quality values from the balancing sheets (Crafting > Quality Tiers, Processing > Accessibility).</summary>
    [CreateAssetMenu(menuName = "Armotheca/Crafting/Crafting Settings")]
    public class CraftingSettings : ScriptableObject
    {
        [field: SerializeField] public int StandardFrom { get; private set; }
        [field: SerializeField] public int MasterworkFrom { get; private set; }
        [field: SerializeField] public int FlawlessFrom { get; private set; }
        [field: SerializeField] public int Baseline { get; private set; }   // result when a mini-game is skipped
    }

    // CraftingCatalog (SO, as in the build): Settings, Stocks, Modifiers, WeaponTypes; TryGetStock(id), Modifier(id), TryGetWeaponType(a, b).

    public static class QualityRules
    {
        // The range is part of the locked stat model, not a balancing value.
        public const int Min = 1;
        public const int Max = 100;

        public static int Clamp(int quality) => Mathf.Clamp(quality, Min, Max);

        public static QualityTier GetTier(int quality, CraftingSettings settings)
        {
            quality = Clamp(quality);
            if (quality >= settings.FlawlessFrom) return QualityTier.Flawless;
            if (quality >= settings.MasterworkFrom) return QualityTier.Masterwork;
            return quality >= settings.StandardFrom ? QualityTier.Standard : QualityTier.Crude;
        }

        /// <summary>Integer average of the two parts; a half rounds up.</summary>
        public static int Combine(int foundationQuality, int payloadQuality) =>
            Clamp((foundationQuality + payloadQuality + 1) / 2);
    }

    /// <summary>The typed view of Core's ItemPart.</summary>
    public readonly struct WeaponComponentData
    {
        public readonly string StockId;
        public readonly ComponentKind Kind;
        public readonly int Quality;
        public readonly ModifierMark First;
        public readonly ModifierMark Second;

        public WeaponComponentData(string stockId, ComponentKind kind, int quality, ModifierMark first = default, ModifierMark second = default)
        {
            StockId = stockId;
            Kind = kind;
            Quality = QualityRules.Clamp(quality);
            First = first;
            Second = second;
        }

        public bool IsPayload => Kind is ComponentKind.Blade or ComponentKind.Core;

        public WeaponComponentData WithMarks(ModifierMark first, ModifierMark second) => new(StockId, Kind, Quality, first, second);
        public ItemPart ToPart() => new(StockId, (byte)Kind, (byte)Quality, First, Second);
        public static WeaponComponentData FromPart(in ItemPart part) =>
            new(part.StockId, (ComponentKind)part.Kind, part.Quality, part.First, part.Second);
        public ItemValue ToItem() => ItemValue.Component(ToPart());
    }

    /// <summary>What sits where, and how a modifier gets in. Pure.</summary>
    public static class ModifierRules
    {
        /// <summary>The item is a component of one of these kinds, or a weapon that has one.</summary>
        public static bool HasPart(in ItemValue item, IReadOnlyList<ComponentKind> kinds) => TryFindPart(item, kinds, out _, out _);

        public static bool CanFit(in ItemValue item, IReadOnlyList<ComponentKind> kinds, ModifierDefinition modifier, CraftingCatalog data)
        {
            if (!TryFindPart(item, kinds, out WeaponComponentData part, out _)) return false;
            return IsFreeFor(part.First, modifier, data) || IsFreeFor(part.Second, modifier, data);
        }

        /// <summary>Replaces the mark of the same group anywhere on the item, then marks the meant component. Ask CanFit first.</summary>
        public static ItemValue Fit(in ItemValue item, IReadOnlyList<ComponentKind> kinds, ModifierDefinition modifier, CraftingCatalog data)
        {
            TryFindPart(item, kinds, out _, out bool isSecond);
            WeaponComponentData first = Without(WeaponComponentData.FromPart(item.First), modifier.Group, data);
            if (item.Category == ItemCategory.Component) return Marked(first, modifier).ToItem();

            WeaponComponentData second = Without(WeaponComponentData.FromPart(item.Second), modifier.Group, data);
            if (isSecond) second = Marked(second, modifier);
            else first = Marked(first, modifier);
            return ItemValue.Weapon(first.ToPart(), second.ToPart());
        }

        private static WeaponComponentData Marked(in WeaponComponentData part, ModifierDefinition modifier)
        {
            var mark = new ModifierMark((byte)modifier.Id);
            return part.First.IsNone ? part.WithMarks(mark, part.Second) : part.WithMarks(part.First, mark);
        }

        private static WeaponComponentData Without(in WeaponComponentData part, ModifierGroup group, CraftingCatalog data) =>
            part.WithMarks(IsOf(part.First, group, data) ? default : part.First, IsOf(part.Second, group, data) ? default : part.Second);

        private static bool IsFreeFor(in ModifierMark mark, ModifierDefinition modifier, CraftingCatalog data) =>
            mark.IsNone || IsOf(mark, modifier.Group, data);

        private static bool IsOf(in ModifierMark mark, ModifierGroup group, CraftingCatalog data) =>
            !mark.IsNone && data.Modifier((ModifierId)mark.Id).Group == group;

        private static bool TryFindPart(in ItemValue item, IReadOnlyList<ComponentKind> kinds, out WeaponComponentData part, out bool isSecond)
        {
            part = WeaponComponentData.FromPart(item.First);
            isSecond = false;
            if (item.Category is not (ItemCategory.Component or ItemCategory.Weapon)) return false;
            if (Contains(kinds, part.Kind)) return true;
            if (item.Category != ItemCategory.Weapon) return false;

            part = WeaponComponentData.FromPart(item.Second);
            isSecond = true;
            return Contains(kinds, part.Kind);
        }

        private static bool Contains(IReadOnlyList<ComponentKind> kinds, ComponentKind kind)
        {
            for (int i = 0; i < kinds.Count; i++) if (kinds[i] == kind) return true;
            return false;
        }
    }

    /// <summary>How treatments are used up. Pure.</summary>
    public static class TreatmentRules
    {
        public static int LifeLeft(in ModifierMark mark, int life) => Mathf.Max(0, life - mark.Used);

        /// <summary>The weapon comes into a slot in a realm, or its wielder enters with it. Safe to call more than once per expedition.</summary>
        public static ItemValue Enter(in ItemValue weapon, byte expedition, CraftingCatalog data)
        {
            WeaponComponentData foundation = WeaponComponentData.FromPart(weapon.First);
            WeaponComponentData payload = WeaponComponentData.FromPart(weapon.Second);
            if (!data.TryGetStock(foundation.StockId, out StockDefinition timber)) return weapon;

            int life = timber.TreatmentLife;
            return ItemValue.Weapon(
                foundation.WithMarks(Count(foundation.First, life, expedition, data), Count(foundation.Second, life, expedition, data)).ToPart(),
                payload.WithMarks(Count(payload.First, life, expedition, data), Count(payload.Second, life, expedition, data)).ToPart());
        }

        private static ModifierMark Count(in ModifierMark mark, int life, byte expedition, CraftingCatalog data)
        {
            if (mark.IsNone || !data.Modifier((ModifierId)mark.Id).IsTreatment || mark.Expedition == expedition) return mark;
            return mark.Used >= life ? default : new ModifierMark(mark.Id, (byte)(mark.Used + 1), expedition);
        }
    }

    // In the build a readonly struct with a field per group instead of the array: prompts and imps rebuild weapons all the time.
    /// <summary>Immutable runtime weapon. Two stats only: Quality and BaseDamage; the rest is what it carries.</summary>
    public sealed class AssembledWeapon
    {
        private readonly ModifierMark[] _marks = new ModifierMark[4];   // by group

        public WeaponType Type { get; }
        public WeaponComponentData Foundation { get; }
        public WeaponComponentData Payload { get; }
        public int Quality { get; }
        public int BaseDamage { get; }
        public QualityTier Tier { get; }
        public int TreatmentLife { get; }

        /// <summary>The Element of its treatment while that has life left; null for a plain weapon.</summary>
        public ElementType? Element { get; }

        internal AssembledWeapon(WeaponType type, in WeaponComponentData foundation, in WeaponComponentData payload,
                                 StockDefinition foundationStock, StockDefinition payloadStock, CraftingCatalog data)
        {
            Type = type;
            Foundation = foundation;
            Payload = payload;
            Quality = QualityRules.Combine(foundation.Quality, payload.Quality);
            BaseDamage = payloadStock.BaseDamage;
            Tier = QualityRules.GetTier(Quality, data.Settings);
            TreatmentLife = foundationStock.TreatmentLife;
            foreach (ModifierMark mark in new[] { foundation.First, foundation.Second, payload.First, payload.Second })
                if (!mark.IsNone) _marks[(int)data.Modifier((ModifierId)mark.Id).Group] = mark;

            if (Has(ModifierGroup.Element)) Element = data.Modifier(IdOf(ModifierGroup.Element)).Element;
        }

        /// <summary>The mark of a group, spent or not. A realm uses all of them.</summary>
        public ModifierMark MarkOf(ModifierGroup group) => _marks[(int)group];
        public ModifierId IdOf(ModifierGroup group) => (ModifierId)_marks[(int)group].Id;

        /// <summary>For the workshop: carries one of this group, and a treatment still has life.</summary>
        public bool Has(ModifierGroup group)
        {
            ModifierMark mark = _marks[(int)group];
            return !mark.IsNone && (group is ModifierGroup.Basic or ModifierGroup.Shape || TreatmentRules.LifeLeft(mark, TreatmentLife) > 0);
        }

        /// <summary>What is stored and replicated: the two parts. Everything else is recomputed by TryAssemble.</summary>
        public ItemValue ToItem() => ItemValue.Weapon(Foundation.ToPart(), Payload.ToPart());
    }

    public static class WeaponAssembler
    {
        public static AssemblyError TryAssemble(in WeaponComponentData foundation, in WeaponComponentData payload,
                                                CraftingCatalog data, out AssembledWeapon weapon)
        {
            weapon = null;
            if (!data.TryGetWeaponType(foundation.Kind, payload.Kind, out WeaponTypeDefinition weaponType)) return AssemblyError.IncompatibleParts;
            if (!data.TryGetStock(foundation.StockId, out StockDefinition timber) || !data.TryGetStock(payload.StockId, out StockDefinition substance))
                return AssemblyError.UnknownStock;
            if (ShareGroup(foundation, payload, data)) return AssemblyError.SameGroup;

            weapon = new AssembledWeapon(weaponType.Type, foundation, payload, timber, substance, data);
            return AssemblyError.None;
        }

        /// <summary>Rebuilds a weapon from its stored or replicated item value.</summary>
        public static AssemblyError TryAssemble(in ItemValue weaponItem, CraftingCatalog data, out AssembledWeapon weapon)
        {
            weapon = null;
            return weaponItem.Category != ItemCategory.Weapon
                ? AssemblyError.MissingPart
                : TryAssemble(WeaponComponentData.FromPart(weaponItem.First), WeaponComponentData.FromPart(weaponItem.Second), data, out weapon);
        }

        private static bool ShareGroup(in WeaponComponentData a, in WeaponComponentData b, CraftingCatalog data)
        {
            foreach (ModifierMark x in new[] { a.First, a.Second })
                foreach (ModifierMark y in new[] { b.First, b.Second })
                    if (!x.IsNone && !y.IsNone && data.Modifier((ModifierId)x.Id).Group == data.Modifier((ModifierId)y.Id).Group) return true;
            return false;
        }
    }
}
```

- `ItemNaming` builds the name of [M_Weapon_Naming](../../GDD/02_Systems/Crafting/M_Weapon_Naming.md): the word of the Element (`modifier.Burn.word` = "Burning"), payload stock, foundation stock, type, and "of" the Action; both words only while `Has` says so.
- `Fit` clears the mark of the same group on both components before it sets the new one, so a weapon can never end up with two of a group.

### Assembly Bench

```csharp
using System;
using UnityEngine;
using VContainer;
using Armotheca.Core;
using Armotheca.Interaction;

namespace Armotheca.Crafting
{
    /// <summary>
    /// Assembly bench: a Foundation socket, a Payload socket, the mallet strike and an output socket.
    /// Place and take are done by the sockets; the bench only decides where a part goes and when to assemble.
    /// </summary>
    public class AssemblyBench : MonoBehaviour, IInstantInteractable
    {
        private const byte OptionPlace = 0;
        private const byte OptionStrike = 1;
        private const byte OptionTakeWeapon = 2;
        private const byte OptionTakeBack = 3;

        [SerializeField] private ItemSocket _foundationSocket;
        [SerializeField] private ItemSocket _payloadSocket;
        [SerializeField] private ItemSocket _outputSocket;
        [SerializeField] private string _nameKey = "station.assembly_bench";

        [Inject] private CraftingCatalog _data;

        public Transform Transform => transform;
        public string NameKey => _nameKey;

        public event Action<AssembledWeapon> OnPreviewChanged;   // null when not assemblable
        public event Action<AssembledWeapon> OnWeaponAssembled;

        private void Awake()
        {
            _foundationSocket.SetFilter(item => IsPart(item, payload: false));
            _payloadSocket.SetFilter(item => IsPart(item, payload: true));
        }

        public int GetOptions(IInteractor interactor, InteractionOption[] buffer)
        {
            int count = 0;
            if (!_outputSocket.IsEmpty)
            {
                buffer[count++] = new InteractionOption(OptionTakeWeapon, InteractionTrigger.Press, "verb.take",
                                                        _outputSocket.CanTake(interactor));
                return count;
            }

            if (!interactor.HandsFree)
                buffer[count++] = new InteractionOption(OptionPlace, InteractionTrigger.Press, "verb.place",
                                                        CheckPlace(interactor.Hands));
            else if (Preview(out _) == AssemblyError.None)
                buffer[count++] = new InteractionOption(OptionStrike, InteractionTrigger.Press, "verb.strike");
            else if (!_foundationSocket.IsEmpty || !_payloadSocket.IsEmpty)
                buffer[count++] = new InteractionOption(OptionTakeBack, InteractionTrigger.Press, "verb.take");

            return count;
        }

        public bool Interact(byte optionId, IInteractor interactor)
        {
            switch (optionId)
            {
                case OptionPlace: return Place(interactor);
                case OptionStrike: return StrikeMallet();
                case OptionTakeWeapon: return _outputSocket.TryTake(interactor);
                case OptionTakeBack: return TakeBack(interactor);
                default: return false;
            }
        }

        private bool Place(IInteractor interactor)
        {
            if (CheckPlace(interactor.Hands) != BlockedReason.None || !SocketFor(interactor.Hands).TryPlace(interactor)) return false;

            Preview(out AssembledWeapon preview);
            OnPreviewChanged?.Invoke(preview);
            return true;
        }

        /// <summary>Whether the part makes a weapon with what lies in the other socket: players read the reason in the prompt, imps and links ask the same.</summary>
        private BlockedReason CheckPlace(in ItemValue item)
        {
            ItemSocket socket = SocketFor(item);
            if (socket == null) return BlockedReason.WrongItem;
            if (!socket.IsEmpty || !_outputSocket.IsEmpty) return BlockedReason.Occupied;

            ItemSocket other = socket == _payloadSocket ? _foundationSocket : _payloadSocket;
            if (other.IsEmpty) return BlockedReason.None;

            ItemValue weapon = socket == _payloadSocket ? ItemValue.Weapon(other.Content.First, item.First)
                                                        : ItemValue.Weapon(item.First, other.Content.First);
            return WeaponAssembler.TryAssemble(weapon, _data, out _) switch
            {
                AssemblyError.None => BlockedReason.None,
                AssemblyError.SameGroup => BlockedReason.SameGroup,
                _ => BlockedReason.DoesNotFit
            };
        }

        private bool TakeBack(IInteractor interactor)
        {
            bool taken = _payloadSocket.TryTake(interactor) || _foundationSocket.TryTake(interactor);
            if (taken) OnPreviewChanged?.Invoke(null);
            return taken;
        }

        /// <summary>Strike the runed mallet: both parts become one weapon in the output socket.</summary>
        private bool StrikeMallet()
        {
            if (!_outputSocket.IsEmpty || Preview(out AssembledWeapon weapon) != AssemblyError.None) return false;

            _foundationSocket.Remove();
            _payloadSocket.Remove();
            _outputSocket.TryInsert(weapon.ToItem());

            OnPreviewChanged?.Invoke(null);
            OnWeaponAssembled?.Invoke(weapon);
            return true;
        }

        private AssemblyError Preview(out AssembledWeapon weapon)
        {
            weapon = null;
            if (_foundationSocket.IsEmpty || _payloadSocket.IsEmpty) return AssemblyError.MissingPart;
            return WeaponAssembler.TryAssemble(WeaponComponentData.FromPart(_foundationSocket.Content.First),
                                               WeaponComponentData.FromPart(_payloadSocket.Content.First), _data, out weapon);
        }

        private ItemSocket SocketFor(in ItemValue item)
        {
            if (item.Category != ItemCategory.Component) return null;
            return WeaponComponentData.FromPart(item.First).IsPayload ? _payloadSocket : _foundationSocket;
        }

        private static bool IsPart(in ItemValue item, bool payload) =>
            item.Category == ItemCategory.Component && WeaponComponentData.FromPart(item.First).IsPayload == payload;
    }
}
```

---

## Testing Notes

- Unit-test every `(foundation, payload)` pair for correct resolution / rejection, and a pair with two modifiers of one group.
- Fitting: a third modifier into one component is refused; one of a group that is already there replaces it, also when the old one sits on the other half; permanent modifiers never count expeditions.
- Treatments: with life 2 a treatment works on the first and the second expedition, is spent in the workshop after the second and gone on entering the third; leaving and coming back within one expedition counts once; swapping in the realm counts once.
- Assembly Bench: a press at an empty socket gives the first fitting part of the backpack; a part that makes no weapon with the other one is back in the backpack afterwards, or on the floor if the backpack is full.
- Quality averaging rounds half up and stays within 1–100 for all input pairs.
- `BaseDamage` of an assembled weapon always equals its payload's base damage, regardless of quality.
