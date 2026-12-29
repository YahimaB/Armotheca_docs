---
id: Presentation_Architecture
type: architecture
level: presentation
status: Draft
---

# Presentation Architecture

> **Map:** [_Architecture_Map](_Architecture_Map.md) · **Overview:** [Technical Overview §1](../Technical_Overview.md#1-technology-stack-decided) · **Design:** [_UI_Flow](../../GDD/05_UI/_UI_Flow.md) · **Composition:** [UI Composition](../../Guidelines/UI_Composition.md) · **Module:** [_UI_Module](../UI/_UI_Module.md)

The presentation view: how UI, input, animation, VFX, audio and camera are attached to the simulation without becoming part of it. How the interface itself is built (components and services, navigation, uGUI performance) is in [_UI_Module](../UI/_UI_Module.md#rules).

**Contents:** [1. Principle](#1-principle) · [2. Where Presentation Code Lives](#2-where-presentation-code-lives) · [3. Input](#3-input) · [4. Animation, VFX and Audio](#4-animation-vfx-and-audio) · [Testing Notes](#testing-notes) · [Open Technical Questions](#open-technical-questions)

---

## 1. Principle

Presentation is a **one-way projection** of replicated state and events. It reads; it never writes game state. Removing every view from the project would leave a simulation that still runs correctly.

```mermaid
flowchart LR
    subgraph SIM["Simulation (replicated to every peer)"]
        ST["Replicated state<br/>SyncVar, SyncList"]
        EV["Cosmetic events<br/>ObserversRpc"]
    end
    AUTH["Module components<br/>raise C# events, expose actions"]
    subgraph PRES["Presentation (local to each peer)"]
        PRS["UI services<br/>plain C#"]
        LIS["View components<br/>animation, VFX, audio"]
        VW["uGUI views"]
    end
    INP["Input service<br/>action maps, contexts"]
    ST --> AUTH
    EV --> AUTH
    AUTH -->|"OnX events, read-only state"| PRS
    AUTH -->|"OnX events"| LIS
    PRS --> VW
    VW -->|"user gesture"| PRS
    PRS -->|"public action method (intent)"| AUTH
    INP --> PRS
    INP -->|"gameplay actions"| AUTH
```

Consequences:

- **Same code on every peer.** The host player's views subscribe to the same events as a remote client's. No view checks `isServer`.
- **The way back is an intent.** A button does not change state; it calls the module's public action method, which sends the intent ([Network_Architecture §3](Network_Architecture.md#3-command-pipeline)).
- **Views are disposable.** A view can be destroyed, pooled or reloaded at any time; when it comes back it reads current state and is correct. No view holds information that exists nowhere else.

---

## 2. Where Presentation Code Lives

| Kind | Location | Depends on | Example |
| --- | --- | --- | --- |
| Screens, HUD, windows, popups, world-space interfaces | `Armotheca.UI` | The modules it displays | `LetterBoardWorldUI`, `MainMenuScreen` |
| Presentation that is part of a gameplay prefab | The owning module's `View/` folder | That module's events | Mob animation driver, anvil sparks, door surface |
| Shared presentation services (audio playback, pooled one-shot VFX, input, screen navigation) | Interfaces in Core; implementations registered by Core or UI installers | Engine only | Audio service, input service |

The split follows one question: does the view belong to a 3D object's prefab (module `View/`) or to the interface the player reads (UI module)? Either way it only subscribes and renders.

---

## 3. Input

```mermaid
flowchart TB
    DEV["Devices<br/>keyboard, mouse, gamepad"]
    IA["Input System actions<br/>IA_Player, IA_UI"]
    SVC["Input service (Core)<br/>context stack, rebinding, device change"]
    GP["Gameplay readers<br/>owner character only"]
    UIN["uGUI input module<br/>navigation, submit, cancel"]
    DEV --> IA
    IA --> SVC
    SVC -->|"context: Gameplay"| GP
    SVC -->|"context: UI, WorldUI"| UIN
```

- **Actions, not devices.** Gameplay and UI read named actions from the generated action maps. `Keyboard.current`, `Input.GetKey` and hard-coded buttons do not appear in game code.
- **Context stack.** `Gameplay`, `WorldUI`, `UI` and `Locked` contexts enable and disable action maps as a unit. Contexts are pushed and popped by the navigation service and the application flow, never toggled ad hoc by features (two features disabling and re-enabling the same map is how input gets stuck).
- **Only the owner reads input.** Components subscribe to actions when they gain ownership and unsubscribe when they lose it or despawn. A remote player's character has no input code running.
- **Input is sampled in `Update`, consumed by the owner's simulation**; buffered actions (jump buffering, [Movement](../Movement/_Movement_Module.md#technical-specifications)) are stored as timestamps, not as event callbacks firing mid-frame.
- **Device changes** (keyboard ↔ gamepad) raise one event from the input service; prompt glyphs subscribe to it. Steam Deck is the gamepad path with no special case.
- **Rebinding** is saved in local settings ([Data_Architecture §1](Data_Architecture.md#1-data-categories)) as Input System binding overrides.

---

## 4. Animation, VFX and Audio

All three follow the same listener shape: a view component on the prefab subscribes to its authority component and reacts.

| Trigger | Source | Example |
| --- | --- | --- |
| **State** (continuous, late-join safe) | Replicated state → `OnStateChanged` | Movement state drives the Animator; door state drives the portal surface; quality glow on a weapon; the units in a station's slots |
| **Event** (momentary) | Cosmetic `ObserversRpc` → `OnX` | Strike spark, telegraph wind-up, node hit, pressure level-up cue |
| **Local prediction** (owner only) | Input, before the host answers | Swing animation start ([Combat](../Combat/_Combat_Module.md#networking)) |

- **State-driven visuals read state on enable**, so an object that streams in, respawns from a pool or is seen by a late joiner looks right without replaying history.
- **What lies in an inventory is state.** A view shows it by reading the slots on enable and listening to `SlotGroup.OnSlotChanged` ([_Inventory_Module › Events](../Inventory/_Inventory_Module.md#events)): the backpack, the weapon slots, what lies on a station or in a store. A unit on the floor is shown by its `WorldItem`. No view shows an item in a player's hands.
- **Animation events are cosmetic only** (footstep sound, trail on / off). Logic in them would make presentation authoritative. Hit windows and gameplay timing come from tick-based profile data on the host ([Combat](../Combat/_Combat_Module.md#architecture--implementation-approaches)); an Animator is never the clock for a rule.
- **Animator parameters are set from one view component per prefab**, using cached hashes. Gameplay components do not touch the Animator.
- **One-shot VFX and audio go through pooled services**: `Play(cue, position)` returns immediately, the service recycles the instance. Views do not `Instantiate` or `Destroy` effects.
- **Audio routing** uses mixer groups under `MIX_Master`; volume settings write mixer parameters. Music has one player in `RootScope`, because the menu has music too; what it plays is chosen by a selector in `LocalPlayerScope` that follows the local player's location (workshop or a realm), not by scene objects that would overlap when several realms are loaded on the host.
- **Relevance gating.** A view does nothing for objects the local player cannot perceive. This matters most on the host, which has every active realm loaded: realm presentation is disabled for realms the host player is not in ([Performance_Architecture §2](Performance_Architecture.md#2-the-host-is-the-bottleneck)).
- **Camera** is local: one rig that follows the owned character, updated in `LateUpdate`, with realm teleports handled as a cut. Inside a realm the rig is the high fixed camera of [M_Realm_Camera](../../GDD/02_Systems/Exploration/M_Realm_Camera.md); how the rig switches and how occluders fade is in [_Movement_Module › Cameras](../Movement/_Movement_Module.md#cameras).

---

## Testing Notes

- **EditMode:** every UI component has its references and every screen its place on a UI prefab (`ContentTests`). Rules shared by components are tested on their service.
- **PlayMode:** a late-joining client and a client re-entering a realm see correct state on every state-driven view; closing and reopening each interface restores the correct input context.
- **Manual / automated UI pass:** every interface is fully operable with a gamepad (Steam Deck path) and with keyboard and mouse.

---

## Open Technical Questions

- Localisation is not in the stack. Until it is decided, definitions and rules hold text keys (`DisplayNameKey`, `verb.place`) and codes (`BlockedReason`, `RejectionCode`), never display text; the UI resolves them through one text-lookup seam, so a string table can be introduced without touching rules. The naming rule for keys is open ([_Interaction_Module](../Interaction/_Interaction_Module.md#open-technical-questions)).
- Tweening: Animator and hand-written UniTask tweens are sufficient for now; adding a tween library would be a stack decision for [Overview §1](../Technical_Overview.md#1-technology-stack-decided).
- Audio cue asset type (a `ScriptableObject` describing clips, variation and mixer group) and its prefix need an entry in [Assets Naming §5](../../Guidelines/Assets_Naming.md#5-data-assets-scriptableobjects) before the first cue is authored.
- UI that exists in the build and still needs a design doc: [_UI_Flow › Built Without a Doc](../../GDD/05_UI/_UI_Flow.md#built-without-a-doc).
