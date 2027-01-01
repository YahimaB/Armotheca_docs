---
id: _Movement_Module
type: module
module: Movement
namespace: Armotheca.Movement
status: Draft
---

# Movement Module

> **Design:** [_Movement_System](../../GDD/02_Systems/Movement/_Movement_System.md) · **Map:** [_Module_Map](../_Module_Map.md) · **Overview:** [Technical Overview](../Technical_Overview.md)

**Contents:** [Scope](#scope) · [Technical Specifications](#technical-specifications) · [Architecture & Implementation Approaches](#architecture--implementation-approaches) · [States](#states) · [The Player Character](#the-player-character) · [Input](#input) · [Cameras](#cameras) · [Networking](#networking) · [Data](#data) · [Events](#events) · [Unity C# Reference Code](#unity-c-reference-code) · [Testing Notes](#testing-notes) · [Waits for Later Steps](#waits-for-later-steps)

## Scope

| GDD doc | Implemented in |
| --- | --- |
| [_Movement_System](../../GDD/02_Systems/Movement/_Movement_System.md) | [Architecture](#architecture--implementation-approaches), [States](#states) |
| [M_Walk](../../GDD/02_Systems/Movement/M_Walk.md) | [States](#states): `GroundedState`; [Input](#input) for the camera's directions |
| [M_Sprint](../../GDD/02_Systems/Movement/M_Sprint.md) | [States](#states): `GroundedState` |
| [M_Jump](../../GDD/02_Systems/Movement/M_Jump.md) | [States](#states): `GroundedState`, `AirborneState` and the motor's two timers |
| [M_Roll](../../GDD/02_Systems/Movement/M_Roll.md) | [States](#states): `RollingState` |
| [E_Player](../../GDD/03_Entities/Player/E_Player/E_Player.md) | [The Player Character](#the-player-character) |
| [M_Continuous_Interaction › Rooted](../../GDD/02_Systems/Interaction/M_Continuous_Interaction.md#rooted) | [States](#states): `RootedState`; who roots is in [_Interaction_Module › Holds](../Interaction/_Interaction_Module.md#holds) |

The camera that follows the local character has no mechanic doc yet ([_Movement_System › Open Questions](../../GDD/02_Systems/Movement/_Movement_System.md#open-questions)); it is built as [Cameras](#cameras) says, and its values are in the balancing sheet.

---

## Technical Specifications

- **Body:** a kinematic capsule on Unity's `CharacterController`; no rigidbody on a player. The ground check is `CharacterController.isGrounded`.
- **Minimum move distance:** `PlayerMovementController` sets it to 0. The step of one frame is shorter than Unity's default of 1 mm once the frame rate is in the thousands, and would be dropped.
- **Update:** the owner simulates its character once per frame, with the frame's time. `PlayerSteering` does it as an `IPostTickable`, right after the `Update` of every component.
- **Time:** the motor and the states get `now` and `deltaTime` as arguments and never read `Time`.
- **Allocations:** none per frame in the motor, the states, the machine, the reading of input and the camera.
- **Performance budget:** < 0.05 ms per character per frame on target hardware.

---

## Architecture & Implementation Approaches

### Selected: Approach D — State pattern over a plain motor and a plain machine

**Key statements**
- `CharacterMotor`, a plain class, owns the velocities, the timers of coyote time, jump buffer and roll cooldown, and the helpers the states share. It moves the character through `ICharacterBody`.
- Each movement state is a class derived from `AbstractMovementState` that owns its enter and tick logic and its outgoing transitions. A state knows the motor and nothing else.
- `MovementStateMachine`, a plain class, holds the states and is the only place where the state changes: `Step` starts the motor's frame, ticks the current state and, when the tick names another state, enters it and raises `OnStateChanged`.
- A state that must keep simulating in the frame it leaves does so before returning the next state.
- `PlayerMovementController` is a thin `MonoBehaviour`: it is the `ICharacterBody` over `CharacterController`, builds the motor and the machine, and steps the machine when `Simulate(input)` is called. It has no `Update` of its own.
- Other code never reads the internals of a state: it reads `State` and listens to `OnStateChanged`.
- A new move is one more value of `MovementStateId`, one state class with its transitions, and its tuning fields in `MovementSettings`.

**Key decisions**
- The move set is expected to grow.
- The rules of a state and the order of a frame must be testable without a scene ([Technical Overview §3](../Technical_Overview.md#3-architecture-principles)), so neither may sit in a `MonoBehaviour`.
- Every change of state is reported to the host, so there must be exactly one place where the state changes.
- The component that reads the input and the one that simulates must not each have an `Update`: Unity does not fix their order, and a press could wait a frame.

### Rejected

- **Approach A — Single controller with a state enum:** each new move adds branches to the same method, and what a state allows ends up spread over conditions.
- **Approach B — State pattern on the concrete controller:** states hold the `MonoBehaviour`, so they need a scene to be tested.
- **Approach C — State pattern behind a context interface** (built on `master`): the states were plain, but the loop that changes the state sat in the `MonoBehaviour` and could not be tested without a scene; with the locks gone the interface only passed the motor on.

---

## States

The rules are the design's ([Scope](#scope)), and for the rooted state [M_Continuous_Interaction › Rooted](../../GDD/02_Systems/Interaction/M_Continuous_Interaction.md#rooted); this section holds what the code adds to them.

| From | To | When |
| --- | --- | --- |
| `Grounded` | `Rolling` | Roll is pressed, the body is on the ground and the cooldown is over. The frame of the press still moves as it was |
| `Grounded` | `Airborne` | A jump was taken, or the ground is gone and the coyote time has passed |
| `Airborne` | `Grounded` | The body is on the ground and no longer rises |
| `Rolling` | `Grounded` | The roll's duration is over and the body is on the ground |
| `Rolling` | `Airborne` | The roll's duration is over and it is not |
| `Grounded`, `Airborne` | `Rooted` | The character is rooted (`SetRooted(true)`). The machine does this itself, before the state's tick |
| `Rooted` | `Rolling` | Roll is pressed, the body is on the ground and the cooldown is over |
| `Rooted` | `Grounded`, `Airborne` | The root is lifted |

- **Sprint's wider turn** needs no code of its own: both speeds are reached with one acceleration, so the higher one takes longer to turn.
- **Analog input** is the length of the wished direction, at most 1; it scales the speed that is aimed at.
- **Jump height** becomes a take-off speed from the gravity. A frame moves by the mean of its vertical speed before and after gravity, so the height is the same at every frame rate.
- **Coyote time and jump buffer** are two timestamps in the motor: when the body was last on the ground without rising, and when jump was last pressed. A jump happens when both are recent enough, and clears both, so one press and one ledge give one jump.
- **Gravity** always applies. On the ground the vertical speed is held slightly negative, so the capsule stays pressed to slopes and steps.
- **A ceiling ends the rise.** The body tells the motor when its last move was stopped from above (`ICharacterBody.IsBlockedAbove`, the controller's collision flags), and the motor sets a rising vertical speed to zero. Only while rising: Unity's controller also probes upwards by its step offset when it walks, so under a low ceiling it can report a stop from above without a jump.
- **Rooted** is a flag of the motor that whoever roots the character sets and lifts; nobody else may. The state stands still and falls straight down. A roll leaves it while the flag is still set, and the character is rooted again when the roll ends unless the flag was lifted meanwhile. There are no reasons for a root yet, since only a hold roots ([_Interaction_Module › Holds](../Interaction/_Interaction_Module.md#holds)).

---

## The Player Character

The prefab `Prefabs/Characters/PF_Player`, one per player of the session, made of white blocks: a capsule and a block for the face, which shows where the character looks. It is on the layer `Player`.

| Part | Component | Does |
| --- | --- | --- |
| Root | `CharacterController` | The capsule |
| Root | PurrNet `NetworkTransform`: owner authority, position and rotation, adaptive send rate | Sends where the character is from its owner to everyone else |
| Root | `PlayerMovementController` | The body, the motor and the machine ([Architecture](#architecture--implementation-approaches)) |
| Root | `NetworkPlayer` | Whose character it is, and its movement state on the network: below |
| Root | `PlayerBodyView` | Spins the body while the character rolls, on every peer: the stand-in for a roll animation |
| `Body` | — | The pivot the view spins, with the two blocks |
| `Local_Player_Scope` | `LocalPlayerScope`, `MovementPlayerInstaller` | The container of the local player ([Dependency_Injection › Scopes](../Core/Dependency_Injection.md#scopes)); the installer registers this character's `NetworkPlayer` and the `PlayerSteering` |

Other modules add their parts to the prefab: Interaction the component of the host's side of a player's interactions and its installer ([_Interaction_Module](../Interaction/_Interaction_Module.md#architecture--implementation-approaches)), UI the name above a teammate ([_UI_Module › Player Name](../UI/_UI_Module.md#player-name)).

**Spawning.** PurrNet's `PlayerSpawner` in the `Workshop` scene, on `Player_Spawns`, spawns a character for every player who has loaded the scene, at the next of four spawn points, and gives the player its ownership. Only the host spawns, and a character is despawned when its owner disconnects ([_Networking_Module › Setup](../Networking/_Networking_Module.md#setup)).

**`NetworkPlayer`** decides on every peer whether the character is the local player's, when its owner changes. Becoming local:

- starts reporting the state of the machine to the host ([Networking](#networking));
- opens `LocalPlayerScope`, and with it everything that only the local player has.

Despawning, destruction and a change of owner undo both.

**`PlayerSteering`** is a service of that scope, so it exists exactly while the local player has a character. It pushes the input context `Gameplay` ([_Core_Module › Input](../Core/_Core_Module.md#input)) and has the camera follow the character while the scope is being built, steers the character once per frame, and undoes both when the scope closes. A teammate's character runs none of this: its transform and its state arrive from the network.

`NetworkPlayer.PlayerId` is the ID of the character's owner, the one the lobby's member list has, and `PlayerBindings.Nobody` until it has an owner.

---

## Input

- The actions are `Move`, `Look`, `Sprint`, `Jump` and `Roll` of the `Player` map of `Settings/Input/IA_Player`. Their default bindings are the design's: the Player Input of [M_Walk](../../GDD/02_Systems/Movement/M_Walk.md#player-input), [M_Sprint](../../GDD/02_Systems/Movement/M_Sprint.md#player-input), [M_Jump](../../GDD/02_Systems/Movement/M_Jump.md#player-input) and [M_Roll](../../GDD/02_Systems/Movement/M_Roll.md#player-input). `Look` is the mouse and the right stick.
- `PlayerSteering` reads them once per frame, after every `Update` and before the camera moves, so it knows what the network and the interface did in the frame: `Move` as a vector, `Sprint` as held, `Jump` and `Roll` as pressed this frame. `MovementInput` turns the move vector by the camera's yaw, and the frame goes to the controller's `Simulate` in the same call.

---

## Cameras

One camera object for the whole application: `Follow_Camera` on `PF_RootScope`, with the audio listener and `ThirdPersonCamera`. The realm camera, the second way of looking, is not back.

- **It orbits** a pivot above the followed character at a fixed distance, turned by `Look`. A mouse gives a distance and a stick a rate, so the two have a value each. The look sensitivity and the inversion of the user settings apply to both ([_Core_Module › User Settings](../Core/_Core_Module.md#user-settings)).
- **A sphere cast** from the pivot towards the camera pulls it in front of whatever on the default layer stands between; it comes in at once and eases back out. Characters are on their own layer, so they never pull it in.
- **It moves in `LateUpdate`,** after the character, and only while it follows somebody.
- **`Follow(target)`** starts behind the target, looking the way it faces; `Follow(null)` lets go, and the camera stays where it is.
- **`Yaw`** is the direction the camera looks in.

---

## Networking

- **Owner-authoritative movement.** The owning client simulates its character at once, and nobody else does: there is no prediction. `NetworkTransform` sends the transform and the other peers interpolate. The exception this is, and what is traded for it: [Network_Architecture §3](../Architectures/Network_Architecture.md#3-command-pipeline).
- **The host does not check a character's movement.** Each client decides where its own character is, and no peer tests it for a plausible speed or distance. Decided by the owner of the game on 2026-12-30: this is a co-op game, and nobody gains by moving wrongly.
- **The movement state** is a `SyncVar<MovementStateId>` on `NetworkPlayer` that the host owns. The owner reports every change of its machine by a `ServerRpc` and the host writes it. Everyone reads `NetworkPlayer.MovementState`; for the owner that is the state of its own machine, so its own roll does not wait for the way to the host and back.
- **Not an owner-authoritative `SyncVar`,** as on `master`: PurrNet sends such a variable once more when its object is despawned, and a client that leaves has no connection left to send it through, which logs an error on every leave.
- **Late join:** the joiner gets every character with its transform and its state as they are, because both are replicated state. Its own character is spawned when it has loaded the scene.
- **Disconnect:** the leaver's character is despawned by PurrNet's rule, and what it had goes with it ([_Inventory_Module › Player Inventory](../Inventory/_Inventory_Module.md#player-inventory)); the local scope of a leaving player is on their own machine and closes with the session.
- **Bandwidth:** at most one transform per character per tick, none while it stands, and one small message on a change of state.

---

## Data

| Definition (SO) | Field | Supplied by |
| --- | --- | --- |
| `MovementSettings` | `WalkSpeed`, `Acceleration`, `TurnSpeedDegrees` | [Movement › Walk](../../GDD/06_Balancing/Movement.md#walk) |
| `MovementSettings` | `SprintSpeed` | [Movement › Sprint](../../GDD/06_Balancing/Movement.md#sprint) |
| `MovementSettings` | `JumpHeight`, `Gravity` (negative: it points down), `AirControl` (a share, 0 to 1), `CoyoteTime`, `JumpBufferTime` | [Movement › Jump](../../GDD/06_Balancing/Movement.md#jump) |
| `MovementSettings` | `RollDistance`, `RollDuration`, `RollCooldown` | [Movement › Roll](../../GDD/06_Balancing/Movement.md#roll) |
| `MovementSettings` | `CameraDistance`, `CameraPivotHeight`, `CameraPitchMin`, `CameraPitchMax`, `LookDegreesPerPixel`, `StickLookDegreesPerSecond` | [Movement › Camera](../../GDD/06_Balancing/Movement.md#camera) |

The asset is `Data/Settings/Settings_Movement`, referenced by `PlayerMovementController` on `PF_Player` and by `ThirdPersonCamera` on `PF_RootScope`. The type has no defaults: the asset is the one copy of the sheet, and the tests read it.

Runtime state: the motor's velocities and timestamps and the machine's current state, on the owner only. None of it is saved.

---

## Events

| Event | Raised when | Consumed by |
| --- | --- | --- |
| `PlayerMovementController.OnStateChanged`, which is the machine's | The owner's machine has entered another state | `NetworkPlayer`, which reports it to the host; `PlayerInteractor`, which ends a hold on a roll |
| `NetworkPlayer.OnPlayerIdChanged` | The character got or lost its owner | `PlayerNameMarker` |
| `ThirdPersonCamera.OnMoved` | The camera has moved, once per frame while it follows somebody | `PlayerNameMarker`, which turns to it |
| `NetworkPlayer.OnMovementStateChanged` | The state of the character has changed, on every peer: at once for its owner, on arrival for the others | `PlayerBodyView`, which works only while the state is `Rolling` |

---

## Unity C# Reference Code

The one type of `Assets/_Project/Scripts/Movement` that other modules read, as it is built:

```csharp
// Movement/Domain/MovementStateId.cs
namespace Armotheca.Movement
{
    /// <summary>Stable IDs: they are sent over the network.</summary>
    public enum MovementStateId : byte
    {
        Grounded = 0,
        Airborne = 1,
        Rolling = 2,
        Rooted = 3 // the last one: NetworkPlayer lets no higher number through
    }
}
```

The other files, with their path from `Assets/_Project/Scripts`:

| File | What it holds |
| --- | --- |
| `Movement/Data/MovementSettings.cs` | The type of the asset `Settings_Movement` ([Data](#data)) |
| `Movement/Domain/MovementInput.cs` | One frame of input for the machine: the wished direction on the ground, at most 1 long, and the three buttons. Turns a stick and the camera's yaw into that direction |
| `Movement/Domain/ICharacterBody.cs` | The capsule as the motor sees it: grounded, blocked above, forward, move, face. Faked in tests |
| `Movement/Domain/CharacterMotor.cs` | Velocities, timers and the helpers the states share |
| `Movement/Domain/AbstractMovementState.cs` | The base of a state: `Id`, `Enter`, `Tick` |
| `Movement/Domain/GroundedState.cs`, `AirborneState.cs`, `RollingState.cs`, `RootedState.cs` | The four states ([States](#states)) |
| `Movement/Domain/MovementStateMachine.cs` | The states and the one place where the state changes |
| `Movement/Runtime/PlayerMovementController.cs` | `ICharacterBody` over `CharacterController`; owns the motor and the machine |
| `Movement/Runtime/NetworkPlayer.cs` | The character on the network: whose it is, the replicated state, and the opening of the local player's scope |
| `Movement/Runtime/PlayerSteering.cs` | The local player at their character: the input context, the camera, and the buttons that move it |
| `Movement/Runtime/ThirdPersonCamera.cs` | The camera that orbits behind the local character ([Cameras](#cameras)) |
| `Movement/View/PlayerBodyView.cs` | Spins the body while the character rolls |
| `Movement/MovementInstaller.cs` | Registers in the root scope: the `ThirdPersonCamera` of `PF_RootScope` |
| `Movement/MovementPlayerInstaller.cs` | Registers in the local player scope: the character's `NetworkPlayer` and the `PlayerSteering` |
| `Movement/Armotheca.Movement.asmdef` | The assembly of the module; references Core, PurrNet, VContainer and the Input System |

The test tools that play as a player, in `Armotheca.DevTools` ([Module_Architecture §1](../Architectures/Module_Architecture.md#1-assemblies)):

| File | What it holds |
| --- | --- |
| `DevTools/GameDriver.cs` | Plays by key press: a keyboard, a mouse and a gamepad of its own in the Input System, the keys and buttons held, a tap, a click, a hold until a condition, and waiting for one. It also puts the local character in front of a target or a loose stack, which is no key press: walking there would make every test depend on the scene |
| `DevTools/ClientBot.cs` | A build started with `-bot <scenario>` waits for its character, plays the scenario and writes `BOT DONE` into its log |
| `DevTools/Scenarios/MovementScenarios.cs`, `ItemScenarios.cs`, `StationScenarios.cs`, `LetterScenarios.cs`, `BuildingScenarios.cs`, `HelperScenarios.cs`, `ResearchScenarios.cs`, `MerchantScenarios.cs`, `SaveScenarios.cs`, and `ScenarioLog.cs` | The scenarios by subject, each a method and an entry in the list of its file. `move` walks forward and rolls once; `gate` and `hold` use the test targets; `take` takes a unit of a loose stack; `station` sets a station to another work and does a job there; `storage` takes the second stack out of the Raw Shelf in its window; `letter` sends the weapon that a test puts into its backpack in answer to the first letter ([_Orders_Module › Testing Notes](../Orders/_Orders_Module.md#testing-notes)); `build` sets a piece down and moves one ([_Building_Module › Testing Notes](../Building/_Building_Module.md#testing-notes)); `imp` takes an imp off its station and `line` lays the line of a helper ([_Transport_Module › Testing Notes](../Transport/_Transport_Module.md#testing-notes)); and `stacks` writes every stack and every station it sees and every change, and neither of the two ends ([_Inventory_Module › Test Content](../Inventory/_Inventory_Module.md#test-content)) |
| `DevTools/ScreenSteps.cs` | How a test and the bot go through an open screen with the arrow keys |
| `DevTools/ProjectButtons.cs` | Gives the actions the project's buttons while a test or a bot plays, and the player's own back afterwards, without saving |
| `DevTools/Armotheca.DevTools.asmdef` | The assembly; compiled in the Editor and in development builds only |

---

## Testing Notes

- **EditMode, the rules of movement:** the machine, the motor and the states with a fake body and a fixed time step, one test per rule of the four mechanics. The classes share the base `AbstractMovementTests`.
  - **`WalkTests`:** speeds, analog input, turning, the wider turn of a sprint.
  - **`JumpTests`:** jump height, no double jump, coyote time, jump buffer, air control and kept speed; a jump under a low ceiling stops there and drops back as fast as a fall from rest.
  - **`RollTests`:** roll distance, direction and cooldown, no roll in the air.
  - **`RootedTests`:** a rooted character neither walks nor jumps, falls if it is in the air, rolls out of it and walks again when the root is lifted; the values of `MovementStateId`; one `OnStateChanged` per change.
- **PlayMode (`PlayerTests`):** in a hosted session the host has one character of its own, its local scope is open, the input context is `Gameplay` and the camera stands behind it; leaving closes the scope and takes the context away. Keys pressed through `GameDriver` walk, sprint, jump to the jump height and roll the roll distance, and every change of state is told once. A gamepad in the Input System walks with the left stick and turns the camera with the right one.
- **PlayMode, second process (`TwoPlayerTests`):** the test client joins with `-bot move`. On the host a second character appears that the guest owns, its local scope stays closed, its position follows the walk, its state shows the roll, and it is gone when the client's process is killed.
- **By hand, in the Editor:** Play from `Workshop` hosts a session; the character walks, sprints, jumps and rolls, and the camera turns with the mouse.
- **Not tested:** a late joiner seeing a character in the middle of a roll or a jump; a change of owner; latency and packet loss; slopes and steps, since the scene is a flat floor; the real controller under a ceiling, since the scene has none.

---

## Waits for Later Steps

What `Scripts/Movement` holds on `master` and does not hold here ([Rebuild_Plan](../../Development_Phases/Rebuild_Plan.md#the-order)).

- **Reasons for a root** (`LockReason` on `master`): with Combat, whose downed state roots a player who cannot roll out of it.
- **A roll that the host hears of as one:** with Combat, where the host derives the invulnerability from it ([M_Roll › Waits](../../GDD/02_Systems/Movement/M_Roll.md#waits-for-later-steps)).
- **Pushes:** with the first step that needs one. A burst of Blasting Powder waits for it ([M_Item_Conditions › Waits](../../GDD/02_Systems/Inventory/M_Item_Conditions.md#waits-for-later-steps)).
- **Teleports** between the workshop and a realm, the realm camera with its rig switch, and what fades when it hides the player: with Exploration.
- **The colour of a player on their character,** and a character mesh with its animations: when the owner of the game ends the white-block phase.
