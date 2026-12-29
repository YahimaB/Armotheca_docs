---
id: Presentation_Architecture
type: architecture
level: presentation
status: Draft
---

# Presentation Architecture

> **Map:** [_Architecture_Map](_Architecture_Map.md) · **Overview:** [Technical Overview §1](../Technical_Overview.md#1-technology-stack-decided) · **Design:** technical-only (no GDD system) · **Composition:** [UI Composition](../../Guidelines/UI_Composition.md)

The presentation view: how UI, input, animation, VFX, audio and camera are attached to the simulation without becoming part of it.

The game presents nothing yet: no screen, no view, no sound ([Rebuild_Plan](../../Development_Phases/Rebuild_Plan.md)). The principle and the place of presentation code are fixed here; input, and the rules for animation, VFX and audio, wait.

**Contents:** [1. Principle](#1-principle) · [2. Where Presentation Code Lives](#2-where-presentation-code-lives) · [3. Input](#3-input) · [4. Animation, VFX and Audio](#4-animation-vfx-and-audio)

---

## 1. Principle

Presentation is a **one-way projection** of replicated state and events. It reads; it never writes game state. Removing every view from the project would leave a simulation that still runs correctly, which is the state of the build today.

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

What Core and Networking already offer to an interface that does not exist yet: `ISessionService.OnStateChanged` and `OnSessionEnded`, `LobbyService.OnChanged` with `Members`, `AppFlow.OnNotice`, `UserSettingsService.OnChanged`, and the texts of `GameTexts`.

---

## 2. Where Presentation Code Lives

| Kind | Location | Depends on |
| --- | --- | --- |
| Screens, HUD, windows, popups, world-space interfaces | The UI module | The modules it displays |
| Presentation that is part of a gameplay prefab | The owning module's `View/` folder | That module's events |

The split follows one question: does the view belong to a 3D object's prefab (module `View/`) or to the interface the player reads (UI module)? Either way it only subscribes and renders.

A view on a prefab that needs services and nothing from the network derives from `AbstractInjectedView`: it is injected in `Awake` from the scope of its scene and then gets `OnReady` ([Dependency_Injection](../Core/Dependency_Injection.md#unity-c-reference-code)). Nothing derives from it yet.

---

## 3. Input

Not back: action maps, the input service and its contexts return with Movement, the first thing a player controls.

---

## 4. Animation, VFX and Audio

Not back: the rules for views that animate, spark and sound return with the first prefab that has one, the player character of Movement; audio playback with the Feedback module.

One rule already binds whoever builds a view: **state-driven visuals read state on enable**, so an object that is seen late looks right without replaying history, and **momentary effects come from events**.
