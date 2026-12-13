---
id: _Processing_Module
type: module
module: Processing
namespace: Armotheca.Processing
status: Draft
---

# Processing Module

> **Design:** [_Processing_System](../../GDD/02_Systems/Processing/_Processing_System.md) · **Map:** [_Module_Map](../_Module_Map.md) · **Overview:** [Technical Overview](../Technical_Overview.md)

## Scope

| GDD doc | Implemented in |
| --- | --- |
| [M_Resource_Processing](../../GDD/02_Systems/Processing/M_Resource_Processing.md) | [Architecture](#architecture--implementation-approaches) — `Workstation` shell, `StationDefinition`, `ProcessingRecipe` |
| [M_Processing_Mini_Game](../../GDD/02_Systems/Processing/M_Processing_Mini_Game.md) | [Architecture](#architecture--implementation-approaches) — `IProcessStep` implementations (timing strike, temperature hold); [Networking](#networking) |
| Workstations ([E_Smelting_Forge](../../GDD/03_Entities/Props/Workstations/E_Smelting_Forge/E_Smelting_Forge.md), [E_Anvil](../../GDD/03_Entities/Props/Workstations/E_Anvil/E_Anvil.md), [E_Quenching_Basin](../../GDD/03_Entities/Props/Workstations/E_Quenching_Basin/E_Quenching_Basin.md), [E_Woodworking_Lathe](../../GDD/03_Entities/Props/Workstations/E_Woodworking_Lathe/E_Woodworking_Lathe.md), [E_Carving_Bench](../../GDD/03_Entities/Props/Workstations/E_Carving_Bench/E_Carving_Bench.md), [E_Arcane_Extractor](../../GDD/03_Entities/Props/Workstations/E_Arcane_Extractor/E_Arcane_Extractor.md), [E_Purity_Distiller](../../GDD/03_Entities/Props/Workstations/E_Purity_Distiller/E_Purity_Distiller.md)) | [Technical Specifications](#technical-specifications) |

---

## Technical Specifications

- **Stations:** Smelting Forge (+ Bellows), Anvil, Quenching Basin, Woodworking Lathe, Carving Bench, Arcane Extractor, Purity Distiller.
- **Interaction model:** Loading/unloading = `IInstantInteractable`; working = `IContinuousInteractable` (see [Object Interaction](../Interaction/_Interaction_Module.md)).
- **Quality output:** Integer 1–100 collected by `QualityAccumulator` and clamped with `QualityRules` (see [Weapon Crafting](../Crafting/_Crafting_Module.md)). Skipped mini-game → `CraftingSettings.Baseline` ([Processing › Accessibility](../../GDD/06_Balancing/Processing.md#accessibility)).
- **Outputs:** `WeaponComponentData` built with `WeaponComponentData.Create(material, kind, quality)`. Base Damage and Element come from the `ComponentMaterialDefinition`, never from the station.
- **Recipes:** `ProcessingRecipe` ScriptableObjects map input item ID → material definition + output kind per station.
- **Tick rate:** Station logic ticks on the host at 30 Hz; mini-game cursors run client-side and send the timing value with the strike request.

---

## Architecture & Implementation Approaches

### Approach A: Station State Machines on Shared Interaction Contracts

**Key statements**
- Each station is a small state machine (`Empty → Loaded → Working → Done`) in its own class.
- Stations implement the common interaction interfaces; there is no station-specific input code on the player.
- Mini-games are separate components (`TimingStrikeMiniGame`, `TemperatureHoldMiniGame`) that feed a quality delta to the station.

**Pros**
- Mini-games can be reused (e.g. the Uber-Weapon ritual), disabled for accessibility, or swapped.
- Each station is easy to read on its own.

**Cons**
- Seven stations repeat loading, recipe lookup, output and locking.
- Each station replicates its own state, so late join and disconnect handling is written seven times.
- Nothing makes a station use the mini-game components instead of embedding the rules.

### Approach B: One Generic Configurable Station

**Key statements**
- A single `Workstation` component is configured entirely by data.

**Pros**
- No code per station.
- One implementation of loading, output and replication.

**Cons**
- Stations differ enough (heat, strikes, temperature) that the configuration becomes a scripting language.
- Behaviour hidden in assets is hard to debug and to review.

### Approach C: Workstation Shell with Composed Process Steps

**Key statements**
- One `Workstation` authority component owns what every station shares: input and output sockets, recipe lookup, the `Empty → Loaded → Working → Done` state machine, the player lease and replication.
- A `StationDefinition` (SO) lists the station's recipes and its ordered process steps.
- A step is code: a class implementing `IProcessStep` (timing strike, temperature hold, hold-to-work).
- Each step is configured by its own settings asset, filled from the balancing sheet.
- Steps report quality deltas to a pure `QualityAccumulator`.
- The shell builds the output with `WeaponComponentData.Create`, as in Technical Specifications.
- The accessibility skip is handled once, in the shell.
- Ritual mode runs the same steps with stricter settings assets.

**Pros**
- Loading, output, locking and replication exist once.
- Late join and disconnect handling is solved once for all stations.
- A new station is a definition asset and, at most, one new step class.
- Steps and the quality calculation are unit-testable.
- Behaviour stays code, so the configuration does not turn into a scripting language.

**Cons**
- The shell must stay general; a station that does not fit the four-state flow needs its own component.
- The step interface must cover press, hold and timed input without growing.
- More asset types to author per station.

### Selected: Approach C

**Key decisions**
- Seven stations share loading, output, locking and replication; that code must exist once.
- Stations differ in how the work is performed, and that difference is real behaviour, which rules out Approach B.
- Mini-games must be reusable by the forging ritual and skippable for accessibility.
- The quality calculation must be a pure rule fed by balancing data.

---

## Networking

- Host owns station state, inserted items and accumulated quality; they replicate on change as `SyncVar` / `SyncList`.
- Strike requests carry `normalizedTiming` (0–1); the host validates it was sent while a strike was allowed and applies the quality delta.
- Accessibility "auto mini-game" is a per-player setting sent with the interaction request.

---

## Data

| Definition (SO) | Field | Supplied by |
| --- | --- | --- |
| `ProcessingRecipe` | input item → material + output kind | Content data (no balancing values) |
| `StationDefinition` | starting quality | [Processing › Anvil Strike](../../GDD/06_Balancing/Processing.md#anvil-strike) |
| `TimingStrikeSettings` | required strikes, sweet-spot window, strike modifiers | [Processing › Anvil Strike](../../GDD/06_Balancing/Processing.md#anvil-strike) |
| `CraftingSettings` | `Baseline` | [Processing › Accessibility](../../GDD/06_Balancing/Processing.md#accessibility) |
| Temperature-hold step settings | hold duration | [Processing › Heat Regulation](../../GDD/06_Balancing/Processing.md#heat-regulation) |
| `HoldToWorkSettings` (bellows) | heating time, helpers | [Processing › Stations](../../GDD/06_Balancing/Processing.md#stations) |

---

## Events

| Event | Raised when | Consumed by |
| --- | --- | --- |
| `OnStateChanged` | A station moves between `Empty`, `Loaded`, `Working`, `Done` | Station VFX, prompt |
| `OnStrikeFeedback` | A timed press is judged | Mini-game feedback, audio |
| `OnOutputReady` | The last step completes (a component, or an intermediate item such as a hot ingot) | Output tray, audio |

---

## Unity C# Reference Code

### Data and Steps

```csharp
using System;
using System.Collections.Generic;
using UnityEngine;
using Armotheca.Core;
using Armotheca.Crafting;
using Armotheca.Interaction;

namespace Armotheca.Processing
{
    [CreateAssetMenu(menuName = "Armotheca/Processing/Recipe")]
    public class ProcessingRecipe : ScriptableObject
    {
        [field: SerializeField] public string InputItemId { get; private set; }            // e.g. "Ingot_Iron"

        [field: Header("Output: a weapon component...")]
        [field: SerializeField] public ComponentMaterialDefinition OutputMaterial { get; private set; }
        [field: SerializeField] public ComponentKind OutputKind { get; private set; }

        [field: Header("...or an intermediate item (ore → hot ingot)")]
        [field: SerializeField] public string OutputItemId { get; private set; }

        public bool ProducesComponent => string.IsNullOrEmpty(OutputItemId);
    }

    public enum StationState : byte { Empty, Loaded, Working, Done }

    /// <summary>What a station is: its recipes and the ordered steps that turn an input into an output.</summary>
    [CreateAssetMenu(menuName = "Armotheca/Processing/Station")]
    public class StationDefinition : ScriptableObject
    {
        [SerializeField] private List<ProcessingRecipe> _recipes = new();
        [SerializeField] private List<AbstractProcessStepSettings> _steps = new();

        [field: SerializeField] public string NameKey { get; private set; }
        [field: SerializeField] public int StartingQuality { get; private set; }   // Processing balancing sheet

        public IReadOnlyList<ProcessingRecipe> Recipes => _recipes;
        public IReadOnlyList<AbstractProcessStepSettings> Steps => _steps;

        public bool TryFindRecipe(string inputItemId, out ProcessingRecipe recipe)
        {
            for (int i = 0; i < _recipes.Count; i++)
                if (_recipes[i].InputItemId == inputItemId) { recipe = _recipes[i]; return true; }
            recipe = null;
            return false;
        }
    }

    /// <summary>Quality collected over the steps of one job. Plain C#.</summary>
    public sealed class QualityAccumulator
    {
        private int _value;
        private bool _skipped;

        public void Reset(int startingQuality) { _value = startingQuality; _skipped = false; }
        public void Add(int delta) => _value += delta;
        public void MarkSkipped() => _skipped = true;   // accessibility: the player skipped a mini-game

        public int Final(CraftingSettings settings) => _skipped ? settings.Baseline : QualityRules.Clamp(_value);
    }

    public readonly struct StepResult
    {
        public readonly bool Completed;
        public readonly bool Failed;      // ritual settings only; normal processing never fails
        public readonly float Feedback;   // 1 perfect, 0.5 good, -1 off-beat; 0 when the step gives none

        public StepResult(bool completed, bool failed = false, float feedback = 0f)
        {
            Completed = completed;
            Failed = failed;
            Feedback = feedback;
        }
    }

    /// <summary>One way of performing work at a station. Plain C#; created from its settings asset.</summary>
    public interface IProcessStep
    {
        string VerbKey { get; }
        float Progress01 { get; }
        void Begin(uint tick);
    }

    /// <summary>A step driven by presses (anvil strikes, chisel cuts).</summary>
    public interface IPressStep : IProcessStep
    {
        StepResult Press(float normalizedTiming, QualityAccumulator quality);
    }

    /// <summary>A step driven by holding (bellows, lathe, extractor). The station advances Hold on the host tick.</summary>
    public interface IHoldStep : IProcessStep
    {
        HoldProgress Hold { get; }
    }

    /// <summary>Settings asset of one step. Each concrete settings type creates its step (Factory Method).</summary>
    public abstract class AbstractProcessStepSettings : ScriptableObject
    {
        public abstract IProcessStep CreateStep(IHostClock clock);
    }

    [CreateAssetMenu(menuName = "Armotheca/Processing/Steps/Timing Strike")]
    public class TimingStrikeSettings : AbstractProcessStepSettings
    {
        // Processing › Anvil Strike
        [field: SerializeField] public int RequiredStrikes { get; private set; }
        [field: SerializeField, Range(0f, 1f)] public float SweetSpotWindow { get; private set; }
        [field: SerializeField] public int PerfectBonus { get; private set; }
        [field: SerializeField] public int GoodBonus { get; private set; }
        [field: SerializeField] public int OffBeatPenalty { get; private set; }
        [field: SerializeField] public bool FailsOnOffBeat { get; private set; }   // ritual mode

        public override IProcessStep CreateStep(IHostClock clock) => new TimingStrikeStep(this);
    }

    public sealed class TimingStrikeStep : IPressStep
    {
        private readonly TimingStrikeSettings _settings;
        private int _strikes;

        public TimingStrikeStep(TimingStrikeSettings settings) => _settings = settings;

        public string VerbKey => "verb.strike";
        public float Progress01 => (float)_strikes / _settings.RequiredStrikes;
        public void Begin(uint tick) => _strikes = 0;

        public StepResult Press(float normalizedTiming, QualityAccumulator quality)
        {
            float deviation = Mathf.Abs(normalizedTiming - 0.5f);
            float feedback;
            if (deviation <= _settings.SweetSpotWindow * 0.5f) { quality.Add(_settings.PerfectBonus); feedback = 1f; }
            else if (deviation <= _settings.SweetSpotWindow) { quality.Add(_settings.GoodBonus); feedback = 0.5f; }
            else
            {
                if (_settings.FailsOnOffBeat) return new StepResult(completed: false, failed: true, feedback: -1f);
                quality.Add(-_settings.OffBeatPenalty);
                feedback = -1f;
            }

            _strikes++;
            return new StepResult(_strikes >= _settings.RequiredStrikes, feedback: feedback);
        }
    }

    [CreateAssetMenu(menuName = "Armotheca/Processing/Steps/Hold To Work")]
    public class HoldToWorkSettings : AbstractProcessStepSettings
    {
        // Processing › Stations, Interaction › Continuous Interaction
        [field: SerializeField] public string VerbKey { get; private set; }             // "verb.pump", "verb.turn"
        [field: SerializeField] public float DurationSeconds { get; private set; }
        [field: SerializeField] public int MaxHelpers { get; private set; }
        [field: SerializeField] public float ExtraHelperSpeedBonus { get; private set; }
        [field: SerializeField] public float ProgressRetentionSeconds { get; private set; }

        public override IProcessStep CreateStep(IHostClock clock) => new HoldToWorkStep(this, clock);
    }

    public sealed class HoldToWorkStep : IHoldStep
    {
        private readonly HoldToWorkSettings _settings;

        public HoldToWorkStep(HoldToWorkSettings settings, IHostClock clock)
        {
            _settings = settings;
            Hold = new HoldProgress(_settings.DurationSeconds, _settings.MaxHelpers, _settings.ExtraHelperSpeedBonus,
                                    clock.ToTicks(_settings.ProgressRetentionSeconds));
        }

        public HoldProgress Hold { get; }
        public string VerbKey => _settings.VerbKey;
        public float Progress01 => Hold.Progress01;
        public void Begin(uint tick) { }
    }
}
```

### Workstation Shell

```csharp
using System;
using System.Collections.Generic;
using UnityEngine;
using VContainer;
using Armotheca.Core;
using Armotheca.Crafting;
using Armotheca.Interaction;

namespace Armotheca.Processing
{
    /// <summary>
    /// The one station component. Owns what every station shares (sockets, recipe lookup, state machine, worker lock,
    /// replication of State) and runs the steps listed by its StationDefinition. Host-authoritative.
    /// </summary>
    public class Workstation : MonoBehaviour, IInstantInteractable, IContinuousInteractable, IPlayerBound
    {
        private const byte OptionPlace = 0;
        private const byte OptionWork = 1;
        private const byte OptionTake = 2;
        private const ulong NoWorker = ulong.MaxValue;

        [SerializeField] private StationDefinition _definition;
        [SerializeField] private ItemSocket _inputSocket;
        [SerializeField] private ItemSocket _outputSocket;

        [Inject] private IHostClock _clock;
        [Inject] private ICraftingData _craftingData;
        [Inject] private PlayerBindings _playerBindings;

        private readonly List<IProcessStep> _steps = new();
        private readonly QualityAccumulator _quality = new();
        private ProcessingRecipe _recipe;
        private int _stepIndex;
        private ulong _worker = NoWorker;   // exclusive lock for press steps; a lease (IPlayerBound)

        public StationState State { get; private set; } = StationState.Empty;
        public Transform Transform => transform;
        public string NameKey => _definition.NameKey;
        public float Progress01 => State == StationState.Working ? CurrentStep.Progress01 : 0f;

        public event Action<StationState> OnStateChanged;
        public event Action<float> OnStrikeFeedback;   // 1 perfect, 0.5 good, -1 off-beat
        public event Action<ItemValue> OnOutputReady;

        private IProcessStep CurrentStep => _steps[_stepIndex];

        private void Start()   // injected fields are not ready in Awake
        {
            foreach (AbstractProcessStepSettings settings in _definition.Steps) _steps.Add(settings.CreateStep(_clock));
            _inputSocket.SetFilter(item => item.Category == ItemCategory.Material && _definition.TryFindRecipe(item.ItemId, out _));
            _playerBindings.Register(this);
        }

        private void OnDestroy() => _playerBindings.Unregister(this);

        // ---------- Options ----------

        public int GetOptions(IInteractor interactor, InteractionOption[] buffer)
        {
            int count = 0;
            switch (State)
            {
                case StationState.Empty:
                    buffer[count++] = new InteractionOption(OptionPlace, InteractionTrigger.Press, "verb.place",
                                                            _inputSocket.CanPlace(interactor));
                    break;

                case StationState.Loaded:
                case StationState.Working:
                    var trigger = CurrentStep is IHoldStep ? InteractionTrigger.Hold : InteractionTrigger.Press;
                    buffer[count++] = new InteractionOption(OptionWork, trigger, CurrentStep.VerbKey, CanWork(interactor));
                    break;

                case StationState.Done:
                    buffer[count++] = new InteractionOption(OptionTake, InteractionTrigger.Press, "verb.take",
                                                            _outputSocket.CanTake(interactor));
                    break;
            }
            return count;
        }

        private BlockedReason CanWork(IInteractor interactor)
        {
            if (!interactor.HandsEmpty) return BlockedReason.HandsFull;
            if (CurrentStep is IHoldStep hold) return hold.Hold.CanJoin(interactor.PlayerId) ? BlockedReason.None : BlockedReason.Busy;
            return _worker == NoWorker || _worker == interactor.PlayerId ? BlockedReason.None : BlockedReason.Busy;
        }

        // ---------- Press options ----------

        public bool Interact(byte optionId, IInteractor interactor)
        {
            switch (optionId)
            {
                case OptionPlace: return Load(interactor);
                case OptionTake: return Take(interactor);
                case OptionWork: return Press(interactor, null); // pressed without the mini-game: counts as skipped
                default: return false;
            }
        }

        /// <summary>A press with the mini-game result. normalizedTiming is null when the player skips the mini-game.</summary>
        public bool Press(IInteractor interactor, float? normalizedTiming)
        {
            if (State is not (StationState.Loaded or StationState.Working)) return false;
            if (CurrentStep is not IPressStep step || CanWork(interactor) != BlockedReason.None) return false;

            _worker = interactor.PlayerId;
            SetState(StationState.Working);
            if (normalizedTiming == null) _quality.MarkSkipped();

            StepResult result = step.Press(normalizedTiming ?? 0.5f, _quality);
            if (result.Feedback != 0f) OnStrikeFeedback?.Invoke(result.Feedback);
            if (result.Completed) CompleteStep();
            return true;
        }

        private bool Load(IInteractor interactor)
        {
            if (State != StationState.Empty || !_inputSocket.TryPlace(interactor)) return false;

            _definition.TryFindRecipe(_inputSocket.Content.ItemId, out _recipe);
            _quality.Reset(_definition.StartingQuality);
            _stepIndex = 0;
            CurrentStep.Begin(_clock.Tick);
            SetState(StationState.Loaded);
            return true;
        }

        private bool Take(IInteractor interactor)
        {
            if (State != StationState.Done || !_outputSocket.TryTake(interactor)) return false;
            SetState(StationState.Empty);
            return true;
        }

        // ---------- Hold options ----------

        public bool Begin(byte optionId, IInteractor interactor)
        {
            if (optionId != OptionWork || State is not (StationState.Loaded or StationState.Working)) return false;
            if (CurrentStep is not IHoldStep step || CanWork(interactor) != BlockedReason.None) return false;

            step.Hold.Join(interactor.PlayerId, _clock.Tick);
            SetState(StationState.Working);
            return true;
        }

        public void End(IInteractor interactor) => ReleasePlayer(interactor.PlayerId);

        public bool IsHeldBy(ulong playerId) =>
            State == StationState.Working && CurrentStep is IHoldStep step && step.Hold.Has(playerId);

        /// <summary>Host tick while Working: advances the hold step once, whatever the number of helpers.</summary>
        public void HostTick(uint tick)
        {
            if (State != StationState.Working || CurrentStep is not IHoldStep step) return;
            if (!step.Hold.Advance(_clock.TickSeconds, tick)) return;

            step.Hold.ClearHelpers();   // ends the hold for every helper
            CompleteStep();
        }

        /// <summary>Called by End, and through PlayerBindings when the player leaves the session, so a disconnect never leaves the station locked.</summary>
        public void ReleasePlayer(ulong playerId)
        {
            if (_worker == playerId) _worker = NoWorker;
            if (State == StationState.Working && CurrentStep is IHoldStep step) step.Hold.Leave(playerId);
        }

        // ---------- Flow ----------

        private void CompleteStep()
        {
            _worker = NoWorker;
            if (++_stepIndex < _steps.Count)
            {
                CurrentStep.Begin(_clock.Tick);
                SetState(StationState.Loaded);
                return;
            }

            _inputSocket.Remove();
            ItemValue output = _recipe.ProducesComponent
                ? WeaponComponentData.Create(_recipe.OutputMaterial, _recipe.OutputKind, _quality.Final(_craftingData.Settings)).ToItem()
                : ItemValue.Material(_recipe.OutputItemId);
            _outputSocket.TryInsert(output);

            SetState(StationState.Done);
            OnOutputReady?.Invoke(output);
        }

        private void SetState(StationState next)
        {
            if (State == next) return;
            State = next;
            OnStateChanged?.Invoke(next);
        }
    }
}
```

- The anvil is a `Workstation` whose definition lists one `TimingStrikeSettings` step; the smelting forge lists one `HoldToWorkSettings` step (the bellows) and its recipes produce an intermediate item, the hot ingot.
- A station with a new kind of work adds one step class and its settings type; the shell does not change.
- The same step classes run in the forging ritual with stricter settings assets ([_Endgame_Module](../Endgame/_Endgame_Module.md#architecture--implementation-approaches)).

---

## Testing Notes

- Anvil: 3 perfect strikes → 95 (Flawless); 3 off-beat → 35 (Crude); skipped → 60.
- Output Base Damage always equals the recipe material's `BaseDamage`; foundations output 0.
- Bellows with 2 helpers completes in `duration / 1.5`.

---

## Open Technical Questions

- Prefix and folder for `StationDefinition` and the step settings assets in [Assets Naming §5](../../Guidelines/Assets_Naming.md#5-data-assets-scriptableobjects).
- The temperature-hold step (Heat Regulation) is listed in Data but not written yet; it is a third step class beside `TimingStrikeStep` and `HoldToWorkStep`.
