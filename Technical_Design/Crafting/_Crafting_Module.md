---
id: _Crafting_Module
type: module
module: Crafting
namespace: Armotheca.Crafting
status: Draft
---

# Crafting Module

> **Design:** [_Crafting_System](../../GDD/02_Systems/Crafting/_Crafting_System.md) · **Map:** [_Module_Map](../_Module_Map.md) · **Overview:** [Technical Overview](../Technical_Overview.md)

**Contents:** [Scope](#scope) · [Technical Specifications](#technical-specifications) · [Architecture & Implementation Approaches](#architecture--implementation-approaches) · [Networking](#networking) · [Data](#data) · [Events](#events) · [Unity C# Reference Code](#unity-c-reference-code) · [Testing Notes](#testing-notes)

> **Behind the design since 2026-12-27.** A weapon now carries up to four modifiers, two of which fade ([M_Weapon_Modifiers](../../GDD/02_Systems/Crafting/M_Weapon_Modifiers.md)), and its Element comes from a treatment instead of its payload ([M_Element_Effects](../../GDD/02_Systems/Combat/M_Element_Effects.md)). This doc still gives the payload an Element and the weapon no modifiers.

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
| [M_Weapon_Modifiers](../../GDD/02_Systems/Crafting/M_Weapon_Modifiers.md) | Gap: modifiers and treatment life are not designed here |

---

## Technical Specifications

### Weapon Stat Model (Locked)

The two stats and their ranges are locked in [M_Quality](../../GDD/02_Systems/Crafting/M_Quality.md). Adding a stat requires a design revision of the GDD first, then of this model.

| Field | Type | Source |
|---|---|---|
| `Quality` | `int` | Average of both parts; a half rounds up |
| `BaseDamage` | `int` | Base damage of the payload's material |

### Category Resolution

The valid pairs are in [M_Assembly](../../GDD/02_Systems/Crafting/M_Assembly.md#rules). Each pair is one `WeaponTypeDefinition` asset; a pair without one is incompatible.

---

## Architecture & Implementation Approaches

### Selected: Approach C — Weapon types as data and a normalized component value

**Key statements**
- Definitions hold the static data. A crafted part is a readonly value of material ID, kind and quality; element, base damage and display name are read from the material definition when needed.
- `WeaponTypeDefinition` (SO) declares one weapon category, so a new category is data.
- `WeaponAssembler` is pure: it finds the weapon type for the two kinds and builds an immutable `AssembledWeapon`, or returns a reason code that the UI turns into text.
- Tier bands and the skipped-mini-game baseline are fields of `CraftingSettings`, filled from the balancing sheets.
- `AssemblyBench` composes sockets of [_Interaction_Module](../Interaction/_Interaction_Module.md) and only decides where a part goes and when to assemble.

**Key decisions**
- Static data must stay separate from runtime values, and assembly rules must be testable without a scene.
- Design values must come from balancing sheets, not from constants in code.
- A replicated component must be as small as possible and can never disagree with its definition.
- Player-facing text must not be produced by rules.

### Rejected

- **Approach A — Material definitions and pure assembly, categories in code:** a new weapon category edits a `switch` and two enums, and components copy values that the material already has.
- **Approach B — Prefab per weapon:** combinations explode, and a prefab cannot carry the quality of one crafted weapon.

---

## Networking

- Socket contents and assembly are host-authoritative. Clients place, strike and take through the bench's interaction options ([_Interaction_Module › Networking](../Interaction/_Interaction_Module.md#networking)).
- An `AssembledWeapon` is replicated as `{ type, foundation, payload }`; `Quality` and `BaseDamage` are recomputed deterministically on each client.

---

## Data

| Definition (SO) | Field | Supplied by |
| --- | --- | --- |
| `ComponentMaterialDefinition` | `BaseDamage`, element | [Crafting › Payload Damage](../../GDD/06_Balancing/Crafting.md#payload-damage) |
| `CraftingSettings` | tier bands | [Crafting › Quality Tiers](../../GDD/06_Balancing/Crafting.md#quality-tiers) |
| `CraftingSettings` | `Baseline` | [Processing › Accessibility](../../GDD/06_Balancing/Processing.md#accessibility) |
| `WeaponTypeDefinition` | foundation kind, payload kind → weapon type | [Category Resolution](#category-resolution) |
| `AssemblyBench` | locking animation | [Crafting › Assembly](../../GDD/06_Balancing/Crafting.md#assembly) |

---

## Events

| Event | Raised when | Consumed by |
| --- | --- | --- |
| `OnPreviewChanged` | Both sockets hold compatible parts | Bench preview hologram |
| `OnWeaponAssembled` | The mallet locks a weapon | Output riser, audio, VFX |
| `OnIncompatible` | Mismatched parts | Socket error feedback |

---

## Unity C# Reference Code

### Data and Rules

```csharp
using System;
using System.Collections.Generic;
using UnityEngine;
using Armotheca.Core;

namespace Armotheca.Crafting
{
    public enum WeaponType { Sword, Wand, Staff }

    public enum ComponentKind : byte { Hilt, Blade, ShortShaft, LongShaft, Core }

    public enum QualityTier { Crude, Standard, Masterwork, Flawless }

    public enum AssemblyError : byte { None, MissingPart, IncompatibleParts, UnknownMaterial }

    [CreateAssetMenu(menuName = "Armotheca/Crafting/Component Material")]
    public class ComponentMaterialDefinition : ScriptableObject
    {
        [SerializeField] private List<ComponentKind> _allowedKinds = new();

        [field: SerializeField] public string MaterialId { get; private set; }
        [field: SerializeField] public string DisplayNameKey { get; private set; }
        [field: SerializeField] public ElementType Element { get; private set; } = ElementType.Physical;
        [field: SerializeField, Min(0), Tooltip("Only used when this material becomes a Blade or Core.")]
        public int BaseDamage { get; private set; }

        public IReadOnlyList<ComponentKind> AllowedKinds => _allowedKinds;
    }

    /// <summary>One weapon category: which foundation and payload make which weapon (the Category Resolution table).</summary>
    [CreateAssetMenu(menuName = "Armotheca/Crafting/Weapon Type")]
    public class WeaponTypeDefinition : ScriptableObject
    {
        [field: SerializeField] public WeaponType Type { get; private set; }
        [field: SerializeField] public ComponentKind Foundation { get; private set; }
        [field: SerializeField] public ComponentKind Payload { get; private set; }
    }

    /// <summary>Quality values from the balancing sheets (Crafting › Quality Tiers, Processing › Accessibility).</summary>
    [CreateAssetMenu(menuName = "Armotheca/Crafting/Crafting Settings")]
    public class CraftingSettings : ScriptableObject
    {
        [field: SerializeField] public int StandardFrom { get; private set; }
        [field: SerializeField] public int MasterworkFrom { get; private set; }
        [field: SerializeField] public int FlawlessFrom { get; private set; }
        [field: SerializeField] public int Baseline { get; private set; }   // result when a mini-game is skipped
    }

    /// <summary>The definitions the rules read. Implemented over the definition catalog; faked in tests.</summary>
    public interface ICraftingData
    {
        CraftingSettings Settings { get; }
        bool TryGetMaterial(string materialId, out ComponentMaterialDefinition material);
        bool TryGetWeaponType(ComponentKind foundation, ComponentKind payload, out WeaponTypeDefinition weaponType);
    }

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

    /// <summary>A crafted part: material, kind and quality. Everything else is read from the material definition.</summary>
    public readonly struct WeaponComponentData : IEquatable<WeaponComponentData>
    {
        public readonly string MaterialId;
        public readonly ComponentKind Kind;
        public readonly int Quality;

        private WeaponComponentData(string materialId, ComponentKind kind, int quality)
        {
            MaterialId = materialId;
            Kind = kind;
            Quality = quality;
        }

        public bool IsPayload => Kind is ComponentKind.Blade or ComponentKind.Core;
        public bool IsFoundation => !IsPayload;

        public static WeaponComponentData Create(ComponentMaterialDefinition material, ComponentKind kind, int quality) =>
            new(material.MaterialId, kind, QualityRules.Clamp(quality));

        // The typed view of Core's ItemPart.
        public ItemPart ToPart() => new(MaterialId, (byte)Kind, (byte)Quality);
        public static WeaponComponentData FromPart(in ItemPart part) => new(part.MaterialId, (ComponentKind)part.Kind, part.Quality);
        public ItemValue ToItem() => ItemValue.Component(ToPart());

        public bool Equals(WeaponComponentData other) =>
            MaterialId == other.MaterialId && Kind == other.Kind && Quality == other.Quality;
    }

    /// <summary>Immutable runtime weapon. Two stats only: Quality and BaseDamage.</summary>
    public sealed class AssembledWeapon
    {
        public WeaponType Type { get; }
        public WeaponComponentData Foundation { get; }
        public WeaponComponentData Payload { get; }

        public int Quality { get; }
        public int BaseDamage { get; }        // from the payload material
        public QualityTier Tier { get; }
        public ElementType Element { get; }   // from the payload material

        internal AssembledWeapon(WeaponType type, WeaponComponentData foundation, WeaponComponentData payload,
                                 ComponentMaterialDefinition payloadMaterial, CraftingSettings settings)
        {
            Type = type;
            Foundation = foundation;
            Payload = payload;
            Quality = QualityRules.Combine(foundation.Quality, payload.Quality);
            BaseDamage = payloadMaterial.BaseDamage;
            Tier = QualityRules.GetTier(Quality, settings);
            Element = payloadMaterial.Element;
        }

        /// <summary>What is stored and replicated: the two parts. Everything else is recomputed by TryAssemble.</summary>
        public ItemValue ToItem() => ItemValue.Weapon(Foundation.ToPart(), Payload.ToPart());
    }

    public static class WeaponAssembler
    {
        public static AssemblyError TryAssemble(WeaponComponentData foundation, WeaponComponentData payload,
                                                ICraftingData data, out AssembledWeapon weapon)
        {
            weapon = null;
            if (!data.TryGetWeaponType(foundation.Kind, payload.Kind, out WeaponTypeDefinition weaponType))
                return AssemblyError.IncompatibleParts;
            if (!data.TryGetMaterial(payload.MaterialId, out ComponentMaterialDefinition payloadMaterial))
                return AssemblyError.UnknownMaterial;

            weapon = new AssembledWeapon(weaponType.Type, foundation, payload, payloadMaterial, data.Settings);
            return AssemblyError.None;
        }

        /// <summary>Rebuilds a weapon from its stored or replicated item value.</summary>
        public static AssemblyError TryAssemble(in ItemValue weaponItem, ICraftingData data, out AssembledWeapon weapon) =>
            TryAssemble(WeaponComponentData.FromPart(weaponItem.First), WeaponComponentData.FromPart(weaponItem.Second),
                        data, out weapon);
    }
}
```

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

        [Inject] private ICraftingData _data;

        public Transform Transform => transform;
        public string NameKey => _nameKey;

        public event Action<AssembledWeapon> OnPreviewChanged;   // null when not assemblable
        public event Action<AssemblyError> OnIncompatible;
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
                                                        SocketFor(interactor.Hands)?.CanPlace(interactor) ?? BlockedReason.WrongItem);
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
            ItemSocket socket = SocketFor(interactor.Hands);
            if (socket == null || !socket.TryPlace(interactor)) return false;

            AssemblyError error = Preview(out AssembledWeapon preview);
            if (error == AssemblyError.IncompatibleParts)
            {
                // Hand the part that does not fit straight back to the player (see UI doc).
                OnIncompatible?.Invoke(error);
                socket.TryTake(interactor);
                return false;
            }

            OnPreviewChanged?.Invoke(preview);
            return true;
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

- Unit-test every `(foundation, payload)` pair for correct resolution / rejection.
- Quality averaging rounds half up and stays within 1–100 for all input pairs.
- `BaseDamage` of an assembled weapon always equals its payload's base damage, regardless of quality.
