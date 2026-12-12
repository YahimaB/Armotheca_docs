---
id: _Endgame_Module
type: module
module: Endgame
namespace: Armotheca.Endgame
status: Draft
---

# Endgame Module

> **Design:** [_Endgame_System](../../GDD/02_Systems/Endgame/_Endgame_System.md) · **Map:** [_Module_Map](../_Module_Map.md) · **Overview:** [Technical Overview](../Technical_Overview.md)

## Scope

| GDD doc | Implemented in |
| --- | --- |
| [M_Forging_Ritual](../../GDD/02_Systems/Endgame/M_Forging_Ritual.md) | [Architecture](#architecture--implementation-approaches) — `UberRitualDirector`, `RitualDefinition`; [Networking](#networking) |
| [E_Primordial_Catalyst](../../GDD/03_Entities/Items/Catalysts/E_Primordial_Catalyst/E_Primordial_Catalyst.md) | [Technical Specifications](#technical-specifications) — catalyst tracking |
| [E_Great_Crucible](../../GDD/03_Entities/Props/Workstations/E_Great_Crucible/E_Great_Crucible.md) | Ritual start interaction |

---

## Technical Specifications

- **Catalyst tracking:** Set of acquired catalyst IDs, persisted with shop progression.
- **Ritual:** Host-run, networked multi-phase state machine (`Idle → HarmonicSmelting → ArcaneTurning → GlacialQuench → FinalBinding → Completed`).
- **Station reuse:** Phases drive the same station components and mini-games as normal processing (bellows, lathe, timing strike) in a "ritual mode" with stricter windows.
- **Player-count scaling:** Phases that run in parallel with 4 players run sequentially with fewer players.
- **Failure:** A failed phase resets only that phase; catalysts are never consumed until `Completed`.

---

## Architecture & Implementation Approaches

### Approach A: Explicit Phase State Machine with Phase Objects

**Key statements**
- `RitualPhase` objects (one per phase) expose `Begin`, `Tick`, `IsSucceeded`, `IsFailed`.
- `UberRitualDirector` advances phases and broadcasts phase changes for UI, music and VFX.

**Pros**
- Each phase is testable alone.
- Easy to reorder or add phases.

**Cons**
- Every phase is a hand-written class that implements again a mini-game the stations already have.
- Catalyst IDs and the required tier are constants in code and duplicate realm and tier data.
- Phase order is fixed by registration code.
- The player count is captured once, when the ritual begins.

### Approach B: Timeline-driven set piece

**Key statements**
- The ritual is a Timeline with signals for each beat.

**Pros**
- Full control over staging, camera and music.

**Cons**
- Hard to combine with player-driven success and failure.
- Better suited to the victory cinematic only.

### Approach C: Data-Defined Ritual Sequence Reusing Process Steps

**Key statements**
- The phase state machine of Approach A is kept: start, fail → retry the same phase, succeed → next phase.
- A `RitualDefinition` (SO) lists the phases in order.
- Each phase names a process step type, its ritual settings asset, and whether it runs in parallel or in sequence for a given player count.
- `UberRitualDirector` is a generic sequencer over that list.
- Phases drive the same `IProcessStep` implementations as normal processing ([Processing, Approach C](../Processing/_Processing_Module.md#architecture--implementation-approaches)) with stricter settings.
- A phase with no station equivalent (the simultaneous strikes of Final Binding) is its own step class.
- The required catalysts are the `CatalystId`s of the realm definitions; the required tier is data.
- The player count is read at the start of each phase.
- Timeline is used for the victory cinematic only.

**Pros**
- Phase order and strictness are data.
- No second implementation of the station mini-games.
- A new catalyst realm needs no Endgame code.
- Players joining or leaving are handled at phase boundaries.

**Cons**
- Depends on the step abstraction of Processing, which adds an Endgame → Processing dependency.
- Less freedom for one-off scripted spectacle inside a phase.
- A player leaving in the middle of a phase still needs a rule.

### Selected: Approach C

**Key decisions**
- Technical Specifications already require station reuse in "ritual mode".
- Per-phase failure and retry (Approach A) is the specified behaviour and stays.
- Catalyst and tier requirements must have one source.
- Player-count scaling is specified per phase, so it belongs in phase data.
- Timeline cannot express player-driven success and failure.

---

## Networking

- Director runs on the host; phase index, phase progress (0–1) and per-player role assignments replicate at 10 Hz.
- Final Binding requires simultaneous mallet strikes: the host accepts strikes within a ±0.25 s window of each other.

---

## Events

| Event | Raised when | Consumed by |
| --- | --- | --- |
| `OnCatalystAcquired` | A catalyst is brought home | Pedestal, audio |
| `OnPhaseStarted` | A ritual phase begins | UI, music, VFX |
| `OnPhaseFailed` | A ritual phase fails | UI, music |
| `OnUberWeaponForged` | The ritual completes | Victory screen, save |

---

## Unity C# Reference Code

```csharp
using System;
using System.Collections.Generic;
using UnityEngine;
using VContainer;
using Armotheca.Core;
using Armotheca.Processing;
using Armotheca.Progression;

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

        [field: SerializeField] public int RequiredShopTier { get; private set; }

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

    public enum RitualRefusal : byte { None, TierTooLow, CatalystsMissing, AlreadyRunning }

    /// <summary>
    /// Host-side sequencer over a RitualDefinition. Keeps the phase state machine: a failed phase restarts,
    /// a succeeded phase starts the next, the last one completes the ritual. Catalysts are never consumed before that.
    /// </summary>
    public class UberRitualDirector : MonoBehaviour
    {
        [SerializeField] private RitualDefinition _definition;
        [SerializeField] private ShopProgressionManager _progression;   // same scene, lower layer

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
            if (_progression.TierIndex < _definition.RequiredShopTier) return RitualRefusal.TierTooLow;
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

- A phase is a `AbstractProcessStepSettings` asset from [Processing](../Processing/_Processing_Module.md#unity-c-reference-code): the ritual's Harmonic Smelting is a `HoldToWorkSettings` asset, its timed phases are `TimingStrikeSettings` assets with `FailsOnOffBeat` set.
- Final Binding (simultaneous mallet strikes inside a window, see Networking) has no station equivalent; it is one more step class with its own settings type, written when the phase is built.

---

## Open Technical Questions

- What happens to a running phase when a player leaves or joins: fail and retry, or continue with the new count (needs a rule in [M_Forging_Ritual](../../GDD/02_Systems/Endgame/M_Forging_Ritual.md)).
- Prefix and folder for `RitualDefinition` in [Assets Naming §5](../../Guidelines/Assets_Naming.md#5-data-assets-scriptableobjects).
