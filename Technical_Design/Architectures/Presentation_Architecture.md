---
id: Presentation_Architecture
type: architecture
level: presentation
status: Draft
---

# Presentation Architecture

> **Map:** [_Architecture_Map](_Architecture_Map.md) · **Overview:** [Technical Overview §1](../Technical_Overview.md#1-technology-stack-decided) · **Design:** technical-only (no GDD system) · **Composition:** [UI Composition](../../Guidelines/UI_Composition.md)

The presentation view: how UI, input, animation, VFX, audio and camera are attached to the simulation without becoming part of it.

The game presents little yet: characters, loose stacks, storages and test targets of white blocks, a camera, the first screens, the backpack and the interaction prompt as flat panels, and no sound ([Rebuild_Plan](../../Development_Phases/Rebuild_Plan.md)). The principle, the place of presentation code and input are fixed here; most rules for animation, VFX and audio wait.

**Contents:** [1. Principle](#1-principle) · [2. Where Presentation Code Lives](#2-where-presentation-code-lives) · [3. Input](#3-input) · [4. Animation, VFX and Audio](#4-animation-vfx-and-audio)

---

## 1. Principle

Presentation is a **one-way projection** of replicated state and events. It reads; it never writes game state. Removing every view from the project would leave a simulation that still runs correctly.

```mermaid
flowchart LR
    subgraph SIM["Simulation (replicated to every peer)"]
        ST["Replicated state"]
        EV["Cosmetic events"]
    end
    AUTH["Module components and services<br/>raise C# events, expose actions"]
    subgraph PRES["Presentation (local to each peer)"]
        LIS["View components<br/>animation, VFX, audio"]
        VW["Interface"]
    end
    ST --> AUTH
    EV --> AUTH
    AUTH -->|"OnX events, read-only state"| VW
    AUTH -->|"OnX events"| LIS
    VW -->|"public action method (intent)"| AUTH
```

Consequences:

- **Same code on every peer.** The host player's views subscribe to the same events as a remote client's. No view checks `isServer`.
- **The way back is an intent.** A button does not change state; it calls the module's public action method, which sends the intent ([Network_Architecture §3](Network_Architecture.md#3-command-pipeline)).
- **Views are disposable.** A view can be destroyed, pooled or reloaded at any time; when it comes back it reads current state and is correct. No view holds information that exists nowhere else.

How the interface is built on this principle, with injected components and services: [_UI_Module](../UI/_UI_Module.md#architecture--implementation-approaches).

---

## 2. Where Presentation Code Lives

| Kind | Location | Depends on |
| --- | --- | --- |
| Screens, HUD, windows, popups, world-space interfaces | The UI module | The modules it displays |
| Presentation that is part of a gameplay prefab | The owning module's `View/` folder | That module's events |

The split follows one question: does the view belong to a 3D object's prefab (module `View/`) or to the interface the player reads (UI module)? Either way it only subscribes and renders.

A view on a prefab that needs services and nothing from the network derives from `AbstractInjectedView`: it is injected in `Awake` from the scope of its scene and then gets `OnReady` ([Dependency_Injection](../Core/Dependency_Injection.md#unity-c-reference-code)). `PlayerNameMarker`, the name above a teammate, is one. `PlayerBodyView` in Movement's `View/` needs no service.

---

## 3. Input

```mermaid
flowchart LR
    DEV["Devices<br/>keyboard, mouse, gamepad"]
    IA["Input System actions<br/>IA_Player"]
    SVC["InputService (Core)<br/>context stack"]
    GP["Gameplay readers<br/>owner character, camera, interactor"]
    UI["Interface readers<br/>the back button, the backpack and drop buttons"]
    NAV["UiNavigator (UI)<br/>a screen is open"]
    DEV --> IA
    IA --> SVC
    SVC -->|"context: Gameplay"| GP
    SVC -->|"context: Interface"| UI
    NAV -->|"pushes and pops Interface"| SVC
```

- **Actions, not devices.** Game code reads named actions of the action maps. `Keyboard.current`, `Input.GetKey` and hard-coded buttons do not appear in it.
- **Context stack.** Which action map is on is decided by the stack of contexts in Core's `InputService` ([_Core_Module › Input](../Core/_Core_Module.md#input)). Contexts are pushed and popped, never toggled ad hoc: two features that disable and enable the same map are how input gets stuck.
- **What is visible decides the context.** The one navigation service pushes the interface's context with the first open screen and pops it with the last, so the input can never disagree with what the player sees ([_UI_Module › Navigation](../UI/_UI_Module.md#navigation)).
- **Buttons are named, never written down.** A prompt asks `ButtonNames` for the name of an action's button and follows its event, so it shows the player's own button for the device in use ([_Core_Module › Key Bindings](../Core/_Core_Module.md#key-bindings)).
- **Only the owner reads input.** A component starts reading when its character becomes the local player's and stops when it ceases to be. A teammate's character has no input code running.
- **Input is sampled in `Update` and consumed by the owner's simulation in the same call.** A buffered action, such as the jump buffer, is stored as a timestamp, not as an event callback that fires in the middle of a frame.

---

## 4. Animation, VFX and Audio

A view component on the prefab follows its authority component and reacts. Two are built: `PlayerBodyView` turns the body of a character while its replicated movement state is `Rolling`, and `LooseStackView` shows the unit of a loose stack.

- **State-driven visuals read state on enable**, so an object that is seen late looks right without replaying history, and **momentary effects come from events**.
- **Camera** is local: one rig that follows the owned character and moves in `LateUpdate` ([_Movement_Module › Cameras](../Movement/_Movement_Module.md#cameras)).

Not back: the rules for animators, pooled effects and audio routing, with the first prefab that has an animator or a sound; audio playback with the Feedback module.
