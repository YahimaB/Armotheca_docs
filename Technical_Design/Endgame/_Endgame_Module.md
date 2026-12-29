---
id: _Endgame_Module
type: module
module: Endgame
namespace: Armotheca.Endgame
status: Draft
---

# Endgame Module

> **Design:** [_Endgame_System](../../GDD/02_Systems/Endgame/_Endgame_System.md) · **Map:** [_Module_Map](../_Module_Map.md) · **Overview:** [Technical Overview](../Technical_Overview.md)

**Contents:** [Scope](#scope) · [Technical Specifications](#technical-specifications) · [Architecture & Implementation Approaches](#architecture--implementation-approaches) · [Networking](#networking) · [Data](#data) · [Events](#events) · [Unity C# Reference Code](#unity-c-reference-code) · [Open Technical Questions](#open-technical-questions)

## Scope

| GDD doc | Implemented in |
| --- | --- |
| [M_Forging_Ritual](../../GDD/02_Systems/Endgame/M_Forging_Ritual.md) | [Architecture](#architecture--implementation-approaches) — `UberRitualDirector`, `RitualDefinition`; [Networking](#networking) |
| [M_Prestige](../../GDD/02_Systems/Endgame/M_Prestige.md) | Not specified yet |
| [E_Primordial_Catalyst](../../GDD/03_Entities/Items/Catalysts/E_Primordial_Catalyst/E_Primordial_Catalyst.md) | [Technical Specifications](#technical-specifications) — catalyst tracking |
| [E_Great_Crucible](../../GDD/03_Entities/Props/Workstations/E_Great_Crucible/E_Great_Crucible.md) | Ritual start interaction |

---

## Technical Specifications

- **Rules:** Phase order, scaling with the number of players and what a failure costs are in [M_Forging_Ritual](../../GDD/02_Systems/Endgame/M_Forging_Ritual.md#rules).
- **Catalysts:** The acquired catalyst IDs are Endgame's own save section ([Data_Architecture §6](../Architectures/Data_Architecture.md#6-persistence)).
- **Bringing one home:** A catalyst is a unit in a player's backpack until it stands on the display pedestal. The pedestal has a `StorageInventory` of the [Inventory module](../Inventory/_Inventory_Module.md#inventories) with one slot for each catalyst, and its filter takes a required one that is not there yet. A press gives the first such unit from the backpack, and its ID is registered.
- **Start:** The Great Crucible starts the ritual; `CheckBegin` returns why it cannot. The four catalysts are its only condition. That the Crucible can be reached at all is a gate of the workshop ([_Progression_Module › Gates](../Progression/_Progression_Module.md#gates)), not of the ritual.

---

## Architecture & Implementation Approaches

### Selected: Approach C — Data-defined ritual sequence reusing process steps

**Key statements**
- `UberRitualDirector` is a generic sequencer over the ordered phases of a `RitualDefinition` (SO): a failed phase restarts, a succeeded one starts the next.
- Each phase names its step settings asset and from how many players it runs in parallel instead of in sequence.
- Phases run the same `IProcessStep` classes as the stations ([_Processing_Module](../Processing/_Processing_Module.md#architecture--implementation-approaches)), with stricter settings.
- A phase with no station equivalent (the simultaneous strikes of Final Binding) is its own step class.
- The required catalysts are the `CatalystId`s of the realm definitions, so a new catalyst realm needs no Endgame code.
- The player count is read at the start of each phase.
- Timeline is used for the victory cinematic only.

**Key decisions**
- The station mini-games must not be implemented a second time.
- Failure and retry happen per phase.
- Catalyst requirements must have one source.
- Player-count scaling is specified per phase, so it belongs in phase data.

### Rejected

- **Approach A — A state machine with one hand-written class per phase:** every phase implements again a mini-game the stations have, and catalyst IDs and the tier are constants in code.
- **Approach B — Timeline-driven set piece:** Timeline cannot express success and failure decided by players.

---

## Networking

- Director runs on the host; phase index, phase progress (0–1) and per-player role assignments replicate at 10 Hz.
- Final Binding: the host compares the ticks of all strikes with the window in [Endgame › Forging Ritual](../../GDD/06_Balancing/Endgame.md#forging-ritual).

---

## Data

| Definition (SO) | Field | Supplied by |
| --- | --- | --- |
| `RitualDefinition` and the step settings of its phases | phases, goals, windows, players for parallel phases | [Endgame › Forging Ritual](../../GDD/06_Balancing/Endgame.md#forging-ritual) |

---

## Events

| Event | Raised when | Consumed by |
| --- | --- | --- |
| `OnCatalystAcquired` | A catalyst is put on the pedestal | Pedestal, audio |
| `OnPhaseStarted` | A ritual phase begins | UI, music, VFX |
| `OnPhaseFailed` | A ritual phase fails | UI, music |
| `OnUberWeaponForged` | The ritual completes | Victory screen, save |

---

## Unity C# Reference Code

**Status**
- The pedestal is not in the code here: `RegisterCatalyst` gets only an ID. In the design that is the ID of the unit its `StorageInventory` has taken.

```csharp
using System;
using System.Collections.Generic;
using UnityEngine;
using VContainer;
using Armotheca.Core;
using Armotheca.Processing;

namespace Armotheca.Endgame
{
    public enum RitualPhaseId : byte
    {
        Idle,
        HarmonicSmelting,
        ArcaneTurning,
        GlacialQuench,
        FinalBinding,
        Completed
    }

    /// <summary>One phase of the ritual: which step runs, with which (stricter) settings.</summary>
    [Serializable]
    public class RitualPhaseEntry
    {
        [field: SerializeField] public RitualPhaseId Id { get; private set; }
        [field: SerializeField] public AbstractProcessStepSettings Step { get; private set; }      // a ritual-mode settings asset
        [field: SerializeField] public int MinPlayersForParallel { get; private set; }     // below this the phase runs in sequence
    }

    /// <summary>The whole ritual as data: requirements and the ordered phases.</summary>
    [CreateAssetMenu(menuName = "Armotheca/Endgame/Ritual")]
    public class RitualDefinition : ScriptableObject
    {
        [SerializeField] private List<RitualPhaseEntry> _phases = new();

        public IReadOnlyList<RitualPhaseEntry> Phases => _phases;
    }

    /// <summary>Catalysts brought home. Persisted as this module's save section (Progression's ISaveSection).</summary>
    [Serializable]
    public class UberWeaponProgress
    {
        public List<string> AcquiredCatalysts = new();

        public bool Has(string id) => AcquiredCatalysts.Contains(id);

        public bool HasAll(IReadOnlyList<string> requiredIds)
        {
            for (int i = 0; i < requiredIds.Count; i++)
                if (!Has(requiredIds[i])) return false;
            return true;
        }

        public bool TryRegister(string id, IReadOnlyList<string> requiredIds)
        {
            if (Has(id)) return false;
            for (int i = 0; i < requiredIds.Count; i++)
                if (requiredIds[i] == id) { AcquiredCatalysts.Add(id); return true; }
            return false;   // not a catalyst
        }
    }

    public enum RitualRefusal : byte { None, CatalystsMissing, AlreadyRunning }

    /// <summary>
    /// Host-side sequencer over a RitualDefinition. Keeps the phase state machine: a failed phase restarts,
    /// a succeeded phase starts the next, the last one completes the ritual. Catalysts are never consumed before that.
    /// </summary>
    public class UberRitualDirector : MonoBehaviour
    {
        [SerializeField] private RitualDefinition _definition;

        [Inject] private IHostClock _clock;

        private readonly QualityAccumulator _quality = new();           // steps need one; the ritual ignores the result
        private IReadOnlyList<string> _requiredCatalystIds = Array.Empty<string>();
        private IProcessStep _step;
        private int _phaseIndex = -1;

        public UberWeaponProgress Progress { get; } = new();

        public RitualPhaseId CurrentPhase =>
            _phaseIndex < 0 ? RitualPhaseId.Idle
            : _phaseIndex >= _definition.Phases.Count ? RitualPhaseId.Completed
            : _definition.Phases[_phaseIndex].Id;

        public float PhaseProgress01 => _step?.Progress01 ?? 0f;
        public bool RunsInParallel { get; private set; }

        public event Action<string> OnCatalystAcquired;
        public event Action<RitualPhaseId> OnPhaseStarted;
        public event Action<RitualPhaseId> OnPhaseFailed;
        public event Action OnUberWeaponForged;

        /// <summary>The catalyst IDs are the CatalystId values of the realm definitions, collected by the composition root.</summary>
        public void Initialize(IReadOnlyList<string> catalystIds) => _requiredCatalystIds = catalystIds;

        public void RegisterCatalyst(string id)
        {
            if (Progress.TryRegister(id, _requiredCatalystIds)) OnCatalystAcquired?.Invoke(id);
        }

        public RitualRefusal CheckBegin()
        {
            if (!Progress.HasAll(_requiredCatalystIds)) return RitualRefusal.CatalystsMissing;
            return CurrentPhase == RitualPhaseId.Idle ? RitualRefusal.None : RitualRefusal.AlreadyRunning;
        }

        public bool TryBegin(int activePlayers)
        {
            if (CheckBegin() != RitualRefusal.None) return false;
            StartPhase(0, activePlayers);
            return true;
        }

        /// <summary>A timed press from a player during a press phase (the same intent the stations use).</summary>
        public void Press(float normalizedTiming, int activePlayers)
        {
            if (_step is not IPressStep press) return;
            Resolve(press.Press(normalizedTiming, _quality), activePlayers);
        }

        /// <summary>The running hold phase, if any. Players join and leave through its Hold, as at a station.</summary>
        public IHoldStep CurrentHoldStep => _step as IHoldStep;

        public void HostTick(uint tick, int activePlayers)
        {
            if (_step is IHoldStep hold && hold.Hold.Advance(_clock.TickSeconds, tick))
            {
                hold.Hold.ClearHelpers();
                Resolve(new StepResult(completed: true), activePlayers);
            }
        }

        private void Resolve(StepResult result, int activePlayers)
        {
            if (result.Failed)
            {
                OnPhaseFailed?.Invoke(CurrentPhase);
                StartPhase(_phaseIndex, activePlayers);   // retry the same phase; catalysts are kept
            }
            else if (result.Completed)
            {
                if (_phaseIndex + 1 < _definition.Phases.Count) StartPhase(_phaseIndex + 1, activePlayers);
                else Complete();
            }
        }

        private void StartPhase(int index, int activePlayers)
        {
            _phaseIndex = index;
            RitualPhaseEntry entry = _definition.Phases[index];
            RunsInParallel = activePlayers >= entry.MinPlayersForParallel;   // read at every phase start

            _step = entry.Step.CreateStep(_clock);
            _step.Begin(_clock.Tick);
            OnPhaseStarted?.Invoke(entry.Id);
        }

        private void Complete()
        {
            _phaseIndex = _definition.Phases.Count;
            _step = null;
            OnUberWeaponForged?.Invoke();   // victory screen, unlock Prestige mode, save
        }
    }
}
```

- Harmonic Smelting is a `HoldToWorkSettings` asset; the timed phases are `TimingStrikeSettings` assets with `FailsOnOffBeat` set.
- The step class of Final Binding and its settings type are not in the reference code yet.

---

## Open Technical Questions

- What happens to a running phase when a player leaves or joins: fail and retry, or continue with the new count (needs a rule in [M_Forging_Ritual](../../GDD/02_Systems/Endgame/M_Forging_Ritual.md)).
