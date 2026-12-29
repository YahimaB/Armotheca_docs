---
id: _Movement_Module
type: module
module: Movement
namespace: Armotheca.Movement
status: Draft
---

# Movement Module

> **Design:** [_Movement_System](../../GDD/02_Systems/Movement/_Movement_System.md) · **Map:** [_Module_Map](../_Module_Map.md) · **Overview:** [Technical Overview](../Technical_Overview.md)

**Contents:** [Scope](#scope) · [Technical Specifications](#technical-specifications) · [Architecture & Implementation Approaches](#architecture--implementation-approaches) · [Networking](#networking) · [Input Mapping (Input System)](#input-mapping-input-system) · [Cameras](#cameras) · [Data](#data) · [Events](#events) · [Unity C# Reference Code](#unity-c-reference-code) · [Testing Notes](#testing-notes)

## Scope

| GDD doc | Implemented in |
| --- | --- |
| [_Movement_System](../../GDD/02_Systems/Movement/_Movement_System.md) | [Architecture](#architecture--implementation-approaches) (state capability flags) |
| [M_Walk](../../GDD/02_Systems/Movement/M_Walk.md) | [States](#states) — `GroundedState` |
| [M_Sprint](../../GDD/02_Systems/Movement/M_Sprint.md) | [States](#states) — `GroundedState` |
| [M_Jump](../../GDD/02_Systems/Movement/M_Jump.md) | [States](#states) — `AirborneState`, coyote / buffer timers |
| [M_Roll](../../GDD/02_Systems/Movement/M_Roll.md) | [States](#states) — `RollingState`; [Networking](#networking) for host-side i-frames |
| [E_Player](../../GDD/03_Entities/Player/E_Player/E_Player.md) | [Controller (Context)](#controller-context) |
| [M_Realm_Camera](../../GDD/02_Systems/Exploration/M_Realm_Camera.md) | [Cameras](#cameras) |

---

## Technical Specifications

- **Body:** Kinematic capsule on Unity's `CharacterController`; no rigidbody physics on players. Ground checks use `CharacterController.isGrounded`.
- **Update:** Simulated by the owner in `Update`, with frame-rate-independent integration.
- **Forgiveness:** Coyote time and jump buffering are timers in the motor, shared by all states.
- **Performance budget:** < 0.05 ms per character per frame on target hardware.

---

## Architecture & Implementation Approaches

### Selected: Approach C — State pattern behind a context interface

**Key statements**
- Each movement state is a class that owns its enter, tick and exit logic, its outgoing transitions and its capability flags (`AllowsRoll`).
- States depend on `IMovementContext`, never on `PlayerMovementController`.
- `CharacterMotor`, a plain class, owns velocities, timers and the helpers shared by the states.
- The controller is a thin `MonoBehaviour` that adapts `CharacterController`, input and events to the motor and the states.
- `Tick` receives the frame's input and time and returns the next `MovementStateId`; only the controller changes state.
- A state that must keep simulating in the frame it leaves does so before returning the next state.
- Locks are a set of `LockReason`s, added and removed by their owners; the character is locked while the set is not empty.
- Other systems never read state internals: they listen to `OnStateChanged` and `OnRollStarted`, set locks, and ask the controller `IsHasty`: whether the player sprints, is in the air or rolls.
- Nothing a player carries reaches this module: the backpack changes no speed and blocks no move.

**Key decisions**
- The move set is expected to grow.
- State rules must be testable without a scene ([Technical Overview §3](../Technical_Overview.md#3-architecture-principles)).
- Interaction and downed locks can overlap, so a single lock value is unsafe.
- The owner replicates every state change, so there must be exactly one place where state changes.

### Rejected

- **Approach A — Single controller with a state enum:** each new move adds branches to the same method, and capability rules end up spread over conditions.
- **Approach B — State pattern on the concrete controller:** states hold the `MonoBehaviour`, so they need a scene to be tested, and its single lock lets one system clear another's.

### Adding a New Move (e.g. Climbing)
1. Add an entry to `MovementStateId` (keep values stable — they are sent over the network).
2. Create `ClimbingState : AbstractMovementState` with its `Enter` / `Tick` / `Exit` and capability flags.
3. Register it in `PlayerMovementController.RegisterStates()`.
4. Add the entry transition in the state(s) it starts from (e.g. `AirborneState` detects a climbable surface) and the exit transition inside `ClimbingState`.
5. Add tuning fields to `MovementSettings` and update the state table in [_Movement_System](../../GDD/02_Systems/Movement/_Movement_System.md).

---

## Networking

- **Owner-authoritative movement:** `PlayerMovementController` lives on a networked prefab with PurrNet's `NetworkTransform` set to **owner authority**. The owning client simulates immediately; the transform is sent on the network tick and other clients interpolate.
- **State replication:** On `OnStateChanged`, the owner sends the new `MovementStateId` (and roll start tick) through a `[ServerRpc]`; the host stores it in a `SyncVar<MovementStateId>` that drives animation on all clients.
- **Host validation:** The host rejects implausible moves (speed above sprint max with tolerance, teleport distances) and corrects the owner via a `[TargetRpc]`.
- **Roll invulnerability** is decided on the host by `PlayerVitals` ([_Combat_Module](../Combat/_Combat_Module.md#networking)) from the replicated roll start tick, so a client cannot fake i-frames.
- **Teleports** in and out of realms are requested by the host and done by the owner: [Door_Instances › Networking](../Exploration/Door_Instances.md#networking).
- **Prediction** is not used: [_Networking_Module › Setup](../Networking/_Networking_Module.md#setup).

---

## Input Mapping (Input System)

| Action | Keyboard / Mouse | Gamepad |
|---|---|---|
| Move | WASD | Left stick |
| Sprint (hold) | Left Shift | Left stick press / LB |
| Jump | Space | A / Cross |
| Roll | Left Ctrl / Right Mouse | B / Circle |

---

## Cameras

One camera object in `RootScope`, as in the build, with a rig that is either of two:

| Rig | Where | Does |
| --- | --- | --- |
| `ThirdPersonCamera` | Workshop, void rooms | As built |
| `RealmCamera` | Realms | Stands at a fixed angle and distance with its own field of view ([Exploration › Realm Camera](../../GDD/06_Balancing/Exploration.md#realm-camera)) from the player, looking the way the realm's Entry anchor faces; follows in `LateUpdate`; ignores look input. The audio listener, a child of the camera, stands at the player meanwhile, so sounds are as loud as they are near |

- **`IViewRig`** `{ float Yaw; void Follow(Transform); void Snap(); }` is what both rigs are. `PlayerView`, beside them on the camera, is a rig itself and passes everything to the one in use; `NetworkPlayer` talks to it, so "up" on the stick is away from the camera in both. `PlayerView.Focus` is the point it looks at: markers in the world measure their visible distance from there, so one number is right under both cameras.
- **`ViewSwitch`**, a plain service in `LocalPlayerScope` that lives in Exploration, turns `PlayerView` from one rig to the other when `PlayerSurroundings` reports another realm or none, while the screen is faded. It goes by the place and not by `NetworkPlayer.OnTeleported`, because on a client the realm can announce itself a moment after its player has arrived. It is always a cut.
- **What hides the player:** trees, rocks, walls, the chute and the portal of the realms carry `FadeByCamera` and are listed in the `FadeDirectory`. Ten times a second `RealmCamera` asks it which of their bounds lie between itself and the player; each of those is told to fade, and one that was not told for 0.3 s comes back. No physics, because tree crowns have no collider. A fading object swaps to one shared transparent material in its own colour. A dithered material that keeps the depth buffer whole is left for the real art.
- The interactor's facing weight stays; under this camera the player turns by moving.

## Pushes

`PlayerMovementController.Push(Vector3 velocity)` adds a velocity that decays over 0.4 s to whatever state is active. Only the owner calls it, on an event from the host (the burst of a powder, [_Interaction_Module › Vessels](../Interaction/_Interaction_Module.md#vessels)). It neither interrupts a hold nor blocks input.

---

## Data

| Definition (SO) | Field | Supplied by |
| --- | --- | --- |
| `MovementSettings` | walk speed, acceleration, turn speed | [Movement › Walk](../../GDD/06_Balancing/Movement.md#walk) |
| `MovementSettings` | sprint speed | [Movement › Sprint](../../GDD/06_Balancing/Movement.md#sprint) |
| `MovementSettings` | jump height, gravity, air control, coyote time, jump buffer | [Movement › Jump](../../GDD/06_Balancing/Movement.md#jump) |
| `MovementSettings` | roll distance, duration, invulnerability, cooldown | [Movement › Roll](../../GDD/06_Balancing/Movement.md#roll) |

---

## Events

| Event | Raised when | Consumed by |
| --- | --- | --- |
| `OnStateChanged` | Movement state changes | Animation, network state replication |
| `OnRollStarted` | A roll starts | Interaction (cancels continuous), audio, VFX |

Read without an event: Interaction asks `IsHasty` on the owner for the powder spill and then calls `PlayerInventory.SpillPowder` ([_Inventory_Module › Player Inventory](../Inventory/_Inventory_Module.md#player-inventory)).

---

## Unity C# Reference Code

States receive frame time (`now`, `deltaTime`) as parameters instead of reading `Time`.

**Status**
- `AddLock` and `RemoveLock` are superseded by one method, `SetLock(LockReason, bool)`; the other module docs use that name.
- `IsInvulnerable` is superseded for damage: `PlayerVitals` decides roll invulnerability (see Networking).
- `MovementSettings.CarryingSpeedMultiplier` is gone from the design, and with it the `carrying` parameter of `CharacterMotor.TopSpeed`.
- `IsCarrying` on `IMovementContext` and `PlayerMovementController` is gone from the design. `WantsRoll` and `CanRoll` no longer ask for it.
- `IsHasty` is not in the code here.

### Settings, IDs and Contracts

```csharp
using System;
using UnityEngine;

namespace Armotheca.Movement
{
    /// <summary>Values come from the Movement balancing sheet (see Data).</summary>
    [CreateAssetMenu(menuName = "Armotheca/Movement Settings")]
    public class MovementSettings : ScriptableObject
    {
        [field: Header("Locomotion")]
        [field: SerializeField] public float WalkSpeed { get; private set; }
        [field: SerializeField] public float SprintSpeed { get; private set; }
        [field: SerializeField] public float CarryingSpeedMultiplier { get; private set; }
        [field: SerializeField] public float Acceleration { get; private set; }
        [field: SerializeField] public float TurnSpeedDegrees { get; private set; }

        [field: Header("Jump")]
        [field: SerializeField] public float JumpHeight { get; private set; }
        [field: SerializeField] public float Gravity { get; private set; }
        [field: SerializeField] public float AirControl { get; private set; }
        [field: SerializeField] public float CoyoteTime { get; private set; }
        [field: SerializeField] public float JumpBufferTime { get; private set; }

        [field: Header("Roll")]
        [field: SerializeField] public float RollDistance { get; private set; }
        [field: SerializeField] public float RollDuration { get; private set; }
        [field: SerializeField] public float RollInvulnerableTime { get; private set; }
        [field: SerializeField] public float RollCooldown { get; private set; }
    }

    /// <summary>Stable IDs, replicated over the network and used by animation.</summary>
    public enum MovementStateId : byte
    {
        Grounded = 0,
        Airborne = 1,
        Rolling = 2,
        Locked = 3
    }

    /// <summary>Why the character is rooted. Several reasons can hold at once; each owner removes only its own.</summary>
    [Flags]
    public enum LockReason : byte
    {
        None = 0,
        Interaction = 1 << 0,   // cancelled by rolling
        Downed = 1 << 1         // not cancellable
    }

    /// <summary>One frame of input, already camera-relative. Built by the owner's input reader.</summary>
    public readonly struct MovementInput
    {
        public readonly Vector2 Move;
        public readonly bool SprintHeld;
        public readonly bool JumpPressed;
        public readonly bool RollPressed;

        public MovementInput(Vector2 move, bool sprintHeld, bool jumpPressed, bool rollPressed)
        {
            Move = move;
            SprintHeld = sprintHeld;
            JumpPressed = jumpPressed;
            RollPressed = rollPressed;
        }

        public Vector3 WishDirection => Vector3.ClampMagnitude(new Vector3(Move.x, 0f, Move.y), 1f);
    }

    /// <summary>The physical capsule, as the motor sees it. Implemented over CharacterController; faked in tests.</summary>
    public interface ICharacterBody
    {
        bool IsGrounded { get; }
        Vector3 Forward { get; }
        void Move(Vector3 delta);
        void Face(Vector3 direction, float maxDegrees);   // maxDegrees < 0 snaps
    }

    /// <summary>Everything a state may use. States never see PlayerMovementController.</summary>
    public interface IMovementContext
    {
        MovementSettings Settings { get; }
        CharacterMotor Motor { get; }
        ICharacterBody Body { get; }
        bool IsCarrying { get; }
        bool IsLocked { get; }
        bool HasLock(LockReason reason);
        void RemoveLock(LockReason reason);
        void NotifyJumped();
        void NotifyRollStarted();
    }
}
```

### Motor and Base State

```csharp
using UnityEngine;

namespace Armotheca.Movement
{
    /// <summary>Velocities, forgiveness timers and the helpers shared by all states. Plain C#.</summary>
    public sealed class CharacterMotor
    {
        private readonly ICharacterBody _body;
        private readonly MovementSettings _settings;

        private float _lastGroundedTime = float.NegativeInfinity;
        private float _lastJumpPressedTime = float.NegativeInfinity;
        private float _lastRollEndTime = float.NegativeInfinity;

        public Vector3 PlanarVelocity { get; private set; }
        public float VerticalVelocity { get; private set; }
        public bool IsGrounded => _body.IsGrounded;

        public CharacterMotor(ICharacterBody body, MovementSettings settings)
        {
            _body = body;
            _settings = settings;
        }

        /// <summary>Called once per frame before the state ticks.</summary>
        public void BeginFrame(in MovementInput input, float now)
        {
            if (_body.IsGrounded) _lastGroundedTime = now;
            if (input.JumpPressed) _lastJumpPressedTime = now;
        }

        public float TopSpeed(bool sprinting, bool carrying)
        {
            float speed = sprinting ? _settings.SprintSpeed : _settings.WalkSpeed;
            return carrying ? speed * _settings.CarryingSpeedMultiplier : speed;
        }

        public void ApplyLocomotion(Vector3 wish, float topSpeed, float control, float deltaTime)
        {
            PlanarVelocity = Vector3.MoveTowards(PlanarVelocity, wish * topSpeed, _settings.Acceleration * control * deltaTime);
            if (wish.sqrMagnitude > 0.01f) _body.Face(wish, _settings.TurnSpeedDegrees * deltaTime);
        }

        public void ApplyGravityAndMove(float deltaTime)
        {
            if (_body.IsGrounded && VerticalVelocity < 0f) VerticalVelocity = -2f; // keep snapped to ground
            VerticalVelocity += _settings.Gravity * deltaTime;
            _body.Move((PlanarVelocity + Vector3.up * VerticalVelocity) * deltaTime);
        }

        /// <summary>Consumes a buffered jump if within coyote time. Returns true if a jump happened.</summary>
        public bool TryConsumeJump(float now)
        {
            bool buffered = now - _lastJumpPressedTime <= _settings.JumpBufferTime;
            bool coyote = now - _lastGroundedTime <= _settings.CoyoteTime;
            if (!buffered || !coyote) return false;

            VerticalVelocity = Mathf.Sqrt(-2f * _settings.Gravity * _settings.JumpHeight);
            _lastJumpPressedTime = float.NegativeInfinity;
            _lastGroundedTime = float.NegativeInfinity; // prevents a second coyote jump
            return true;
        }

        public bool CoyoteExpired(float now) => now - _lastGroundedTime > _settings.CoyoteTime;
        public bool RollOffCooldown(float now) => now - _lastRollEndTime >= _settings.RollCooldown;
        public void MarkRollEnded(float now) => _lastRollEndTime = now;
        public void SetPlanarVelocity(Vector3 velocity) => PlanarVelocity = velocity;
    }

    public abstract class AbstractMovementState
    {
        protected readonly IMovementContext Ctx;
        protected MovementSettings Settings => Ctx.Settings;
        protected CharacterMotor Motor => Ctx.Motor;

        protected AbstractMovementState(IMovementContext context) => Ctx = context;

        public abstract MovementStateId Id { get; }

        // Capability flags queried by other systems through the controller.
        public virtual bool AllowsSprint => false;
        public virtual bool AllowsRoll => false;
        public virtual bool IsInvulnerableAt(float now) => false;

        public virtual void Enter(in MovementInput input, float now) { }
        public virtual void Exit(float now) { }

        /// <summary>Simulates one frame and returns the state for the next frame (its own Id to stay).</summary>
        public abstract MovementStateId Tick(in MovementInput input, float deltaTime, float now);

        protected bool WantsRoll(in MovementInput input, float now) =>
            input.RollPressed && AllowsRoll && !Ctx.IsCarrying && Motor.IsGrounded && Motor.RollOffCooldown(now);

        protected MovementStateId GroundedOrAirborne() =>
            Motor.IsGrounded ? MovementStateId.Grounded : MovementStateId.Airborne;
    }
}
```

### States

```csharp
using UnityEngine;

namespace Armotheca.Movement
{
    public sealed class GroundedState : AbstractMovementState
    {
        public GroundedState(IMovementContext ctx) : base(ctx) { }

        public override MovementStateId Id => MovementStateId.Grounded;
        public override bool AllowsSprint => true;
        public override bool AllowsRoll => true;

        public override MovementStateId Tick(in MovementInput input, float dt, float now)
        {
            if (WantsRoll(input, now)) return MovementStateId.Rolling;

            Motor.ApplyLocomotion(input.WishDirection, Motor.TopSpeed(input.SprintHeld, Ctx.IsCarrying), 1f, dt);

            if (Motor.TryConsumeJump(now))
            {
                Ctx.NotifyJumped();
                Motor.ApplyGravityAndMove(dt);
                return MovementStateId.Airborne;
            }

            Motor.ApplyGravityAndMove(dt);

            // Walked off a ledge: stay grounded during coyote time, then fall.
            return !Motor.IsGrounded && Motor.CoyoteExpired(now) ? MovementStateId.Airborne : Id;
        }
    }

    public sealed class AirborneState : AbstractMovementState
    {
        public AirborneState(IMovementContext ctx) : base(ctx) { }

        public override MovementStateId Id => MovementStateId.Airborne;

        public override MovementStateId Tick(in MovementInput input, float dt, float now)
        {
            // Sprint momentum is kept from the ground, but airborne input cannot accelerate past walk speed.
            float topSpeed = Mathf.Max(Motor.TopSpeed(false, Ctx.IsCarrying), Motor.PlanarVelocity.magnitude);
            Motor.ApplyLocomotion(input.WishDirection, topSpeed, Settings.AirControl, dt);

            if (Motor.TryConsumeJump(now)) Ctx.NotifyJumped(); // late coyote jump
            Motor.ApplyGravityAndMove(dt);

            return Motor.IsGrounded && Motor.VerticalVelocity <= 0f ? MovementStateId.Grounded : Id;
        }
    }

    public sealed class RollingState : AbstractMovementState
    {
        private Vector3 _direction;
        private float _startTime;

        public RollingState(IMovementContext ctx) : base(ctx) { }

        public override MovementStateId Id => MovementStateId.Rolling;
        public override bool IsInvulnerableAt(float now) => now - _startTime <= Settings.RollInvulnerableTime;

        public override void Enter(in MovementInput input, float now)
        {
            Vector3 wish = input.WishDirection;
            _direction = wish.sqrMagnitude > 0.01f ? wish.normalized : Ctx.Body.Forward;
            _startTime = now;
            Ctx.Body.Face(_direction, -1f);

            Ctx.RemoveLock(LockReason.Interaction); // rolling cancels interactions
            Ctx.NotifyRollStarted();
        }

        public override MovementStateId Tick(in MovementInput input, float dt, float now)
        {
            Motor.SetPlanarVelocity(_direction * (Settings.RollDistance / Settings.RollDuration));
            Motor.ApplyGravityAndMove(dt);

            if (now - _startTime < Settings.RollDuration) return Id;

            Motor.MarkRollEnded(now);
            Motor.SetPlanarVelocity(_direction * Settings.WalkSpeed);
            return GroundedOrAirborne();
        }
    }

    /// <summary>Rooted by an interaction or by being downed.</summary>
    public sealed class LockedState : AbstractMovementState
    {
        public LockedState(IMovementContext ctx) : base(ctx) { }

        public override MovementStateId Id => MovementStateId.Locked;

        // An interaction lock can be rolled out of; a downed character cannot roll.
        public override bool AllowsRoll => Ctx.HasLock(LockReason.Interaction) && !Ctx.HasLock(LockReason.Downed);

        public override void Enter(in MovementInput input, float now) => Motor.SetPlanarVelocity(Vector3.zero);

        public override MovementStateId Tick(in MovementInput input, float dt, float now)
        {
            if (WantsRoll(input, now)) return MovementStateId.Rolling;

            Motor.SetPlanarVelocity(Vector3.zero);
            Motor.ApplyGravityAndMove(dt);
            return Ctx.IsLocked ? Id : GroundedOrAirborne();
        }
    }
}
```

### Controller (Context)

```csharp
using System;
using System.Collections.Generic;
using UnityEngine;

namespace Armotheca.Movement
{
    /// <summary>
    /// Thin component: adapts CharacterController to the motor, owns the lock set and is the only place
    /// where the state changes. Runs on the owning client.
    /// </summary>
    [RequireComponent(typeof(CharacterController))]
    public class PlayerMovementController : MonoBehaviour, IMovementContext, ICharacterBody
    {
        [SerializeField] private MovementSettings _settings;

        private readonly Dictionary<MovementStateId, AbstractMovementState> _states = new();
        private CharacterController _controller;
        private AbstractMovementState _current;
        private MovementInput _input;
        private LockReason _locks;

        public MovementStateId State => _current.Id;

        // Capability queries for other systems.
        public bool IsInvulnerable => _current.IsInvulnerableAt(Time.time);
        public bool CanSprint => _current.AllowsSprint && !IsLocked;
        public bool CanRoll => _current.AllowsRoll && !IsCarrying && _controller.isGrounded && Motor.RollOffCooldown(Time.time);

        public event Action<MovementStateId> OnStateChanged;
        public event Action OnJumped;
        public event Action OnRollStarted; // PlayerInteractor listens and cancels any continuous interaction

        // ---------- Set by other systems ----------

        public bool IsCarrying { get; set; }
        public void AddLock(LockReason reason) => _locks |= reason;
        public void RemoveLock(LockReason reason) => _locks &= ~reason;

        /// <summary>Called by the owner's input reader once per frame.</summary>
        public void SetInput(in MovementInput value) => _input = value;

        // ---------- IMovementContext ----------

        public MovementSettings Settings => _settings;
        public CharacterMotor Motor { get; private set; }
        public ICharacterBody Body => this;
        public bool IsLocked => _locks != LockReason.None;
        public bool HasLock(LockReason reason) => (_locks & reason) != 0;
        public void NotifyJumped() => OnJumped?.Invoke();
        public void NotifyRollStarted() => OnRollStarted?.Invoke();

        // ---------- ICharacterBody ----------

        public bool IsGrounded => _controller.isGrounded;
        public Vector3 Forward => transform.forward;
        public void Move(Vector3 delta) => _controller.Move(delta);

        public void Face(Vector3 direction, float maxDegrees)
        {
            Quaternion look = Quaternion.LookRotation(direction);
            transform.rotation = maxDegrees < 0f ? look : Quaternion.RotateTowards(transform.rotation, look, maxDegrees);
        }

        // ---------- Lifecycle ----------

        private void Awake()
        {
            _controller = GetComponent<CharacterController>();
            Motor = new CharacterMotor(this, _settings);
            RegisterStates();
            _current = _states[MovementStateId.Grounded];
        }

        /// <summary>Extension point: new moves register their state here.</summary>
        protected virtual void RegisterStates()
        {
            Register(new GroundedState(this));
            Register(new AirborneState(this));
            Register(new RollingState(this));
            Register(new LockedState(this));
        }

        protected void Register(AbstractMovementState state) => _states[state.Id] = state;

        private void Update()
        {
            float now = Time.time;
            Motor.BeginFrame(_input, now);

            // A lock from outside pre-empts every state except an active roll.
            if (IsLocked && State != MovementStateId.Locked && State != MovementStateId.Rolling)
                ChangeState(MovementStateId.Locked, now);

            MovementStateId next = _current.Tick(_input, Time.deltaTime, now);
            if (next != _current.Id) ChangeState(next, now);
        }

        /// <summary>The single transition point: exit, enter, notify (animation and state replication listen).</summary>
        private void ChangeState(MovementStateId id, float now)
        {
            _current.Exit(now);
            _current = _states[id];
            _current.Enter(_input, now);
            OnStateChanged?.Invoke(id);
        }
    }
}
```

---

## Testing Notes

- Edit-mode tests per state: each state's capability flags and transitions can be tested with a stub context.
- Play-mode tests: jump height within ±5% of `JumpHeight`; roll covers `RollDistance` ±10% on flat ground.
- Roll is blocked while the `Downed` lock is held; allowed while only the `Interaction` lock is held (and cancels the interaction).
- Removing the `Interaction` lock while `Downed` is also held leaves the character locked.
- Network soak test with 4 players at 150 ms simulated latency: no visible rubber-banding during sprint/roll; remote animation follows replicated `MovementStateId`.
