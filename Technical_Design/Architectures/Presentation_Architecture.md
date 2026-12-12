---
id: Presentation_Architecture
type: architecture
level: presentation
status: Draft
---

# Presentation Architecture

> **Map:** [_Architecture_Map](_Architecture_Map.md) · **Overview:** [Technical Overview §1](../Technical_Overview.md#1-technology-stack-decided) · **Design:** [_UI_Flow](../../GDD/05_UI/_UI_Flow.md) · **Composition:** [UI Composition](../../Guidelines/UI_Composition.md) · **Module:** [_UI_Module](../UI/_UI_Module.md) · **Related:** [Gameplay_Architecture](Gameplay_Architecture.md) · [Performance_Architecture](Performance_Architecture.md)

The presentation view: how UI, input, animation, VFX, audio and camera are attached to the simulation without becoming part of it. What each screen shows is in the GDD UI docs; element names and hierarchy are in [UI Composition](../../Guidelines/UI_Composition.md); stack choices (uGUI, Input System) are in the Technical Overview.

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

## 3. UI Pattern

**Injected components and services.** A UI component is a `MonoBehaviour` that shows one thing and gets its services through `[Inject]`; a service is plain C# that holds what several components share. There are no presenters. The full rules are in [_UI_Module › Rules](../UI/_UI_Module.md#rules).

```mermaid
classDiagram
    direction LR
    class OrderManager {
        <<Orders authority>>
        +Letters IReadOnlyList
        +OnLettersChanged event
        +RequestDispatch(letterId)
    }
    class LetterSelection {
        <<UI service>>
        +Selected int
        +Pinned int
        +OnChanged event
        +Select(letterId)
        +TogglePin()
    }
    class LetterListPanel {
        <<UI MonoBehaviour>>
    }
    class LetterDossierPanel {
        <<UI MonoBehaviour>>
    }
    class PinnedLetterPanel {
        <<UI MonoBehaviour>>
    }
    class LetterWidget {
        <<row, not injected>>
    }
    LetterSelection --> OrderManager : listens
    LetterListPanel --> LetterSelection
    LetterDossierPanel --> LetterSelection
    PinnedLetterPanel --> LetterSelection
    LetterDossierPanel --> OrderManager : calls actions
    LetterListPanel o-- LetterWidget
```

| Part | Does | Does not |
| --- | --- | --- |
| **UI component** (`<Name><ElementType>`, [Assets Naming §6](../../Guidelines/Assets_Naming.md#6-code)) | Holds uGUI references, shows state, passes on clicks | Decide game rules, reference another UI component beside it |
| **Service** | Holds shared state, raises events, offers actions | Touch `GameObject`s or uGUI types |
| **Module** | Raises events, exposes read-only state and action methods | Know that a UI exists |

- **State is read on enable, changes arrive as events.** This is what makes a component correct for late joiners and after re-opening.
- **Two containers** ([Dependency_Injection › Scopes](../Core/Dependency_Injection.md#scopes)). Menus live in `UiScope` as long as the application. The in-game interface is a prefab that `GameUiScope` sits on; it exists only while the local player's character does, so its components never ask whether a session exists.

---

## 4. Screen Navigation and Layers

Layers and sort orders are defined in [UI Composition §7](../../Guidelines/UI_Composition.md#7-layers-and-sort-order). On top of them, one navigation service in `Armotheca.UI` owns what is open.

```mermaid
stateDiagram-v2
    direction LR
    [*] --> Hud: session starts
    Hud --> WorldUI: use a diegetic interface
    WorldUI --> Hud: close or walk away
    Hud --> Screen: pause, settings
    Screen --> Hud: close
    Screen --> Popup: needs an answer
    Popup --> Screen: answered
    Hud --> Popup: purchase confirmation
    Popup --> Hud: answered
```

- **A stack per modal level.** Screens replace each other, windows stack, a popup blocks everything below until answered. Back / Cancel pops the top entry; the service is the only code that knows what "back" means.
- **Screens are opened by their class** (`Open<LedgerScreen>()`) and read what they show from services. A question that needs an answer goes through `NoticeService`. No caller instantiates a UI prefab itself.
- **The service sets the input context** (§5) when the top entry changes, so input routing cannot disagree with what is visible.
- **Application-level screens** (main menu, lobby, loading) are opened by the application flow ([Application_Architecture §4](Application_Architecture.md#4-application-state-machine)); gameplay code never opens them.
- **Pausing does not stop the simulation** in a session. A pause screen changes the local input context only; `Time.timeScale` is not used as a gameplay mechanism in a networked game.

**World-space (diegetic) interfaces** are World Space canvases on their 3D objects and are not part of the layer stack ([UI Composition §7](../../Guidelines/UI_Composition.md#7-layers-and-sort-order)). They are still opened and closed through the navigation service so that focus, input context and gamepad navigation behave like any other interface.

---

## 5. Input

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

## 6. Animation, VFX and Audio

All three follow the same listener shape: a view component on the prefab subscribes to its authority component and reacts.

| Trigger | Source | Example |
| --- | --- | --- |
| **State** (continuous, late-join safe) | Replicated state → `OnStateChanged` | Movement state drives the Animator; door state drives the portal surface; quality glow on a weapon |
| **Event** (momentary) | Cosmetic `ObserversRpc` → `OnX` | Strike spark, telegraph wind-up, node hit, pressure level-up cue |
| **Local prediction** (owner only) | Input, before the host answers | Swing animation start ([Combat](../Combat/_Combat_Module.md#networking)) |

- **State-driven visuals read state on enable**, so an object that streams in, respawns from a pool or is seen by a late joiner looks right without replaying history.
- **Animation events are cosmetic only** (footstep sound, trail on / off). Hit windows and gameplay timing come from tick-based profile data on the host ([Combat](../Combat/_Combat_Module.md#architecture--implementation-approaches)); an Animator is never the clock for a rule.
- **Animator parameters are set from one view component per prefab**, using cached hashes. Gameplay components do not touch the Animator.
- **One-shot VFX and audio go through pooled services**: `Play(cue, position)` returns immediately, the service recycles the instance. Views do not `Instantiate` or `Destroy` effects.
- **Audio routing** uses mixer groups under `MIX_Master`; volume settings write mixer parameters. Music has one player in `RootScope`, because the menu has music too; what it plays is chosen by a selector in `LocalPlayerScope` that follows the local player's location (workshop or a realm), not by scene objects that would overlap when several realms are loaded on the host.
- **Relevance gating.** A view does nothing for objects the local player cannot perceive. This matters most on the host, which has every active realm loaded: realm presentation is disabled for realms the host player is not in ([Performance_Architecture §3](Performance_Architecture.md#3-the-host-is-the-bottleneck)).
- **Camera** is local: one rig that follows the owned character, updated in `LateUpdate`, with realm teleports handled as a cut.

---

## 7. uGUI Performance Rules

Architecture-level rules that keep UI cost flat; budgets are in [Performance_Architecture](Performance_Architecture.md).

1. **Split canvases by change frequency.** A change to one element rebuilds its whole canvas. Static frames, frequently changing values (timers, progress) and animated elements sit on separate nested canvases.
2. **Hide with the `Canvas` component, not `SetActive`.** Disabling the canvas stops drawing without destroying layout and mesh data; toggling the GameObject rebuilds everything on show.
3. **`Raycast Target` is off by default**, on only for elements that receive pointer input. World-space canvases get an event camera only while in use.
4. **No Layout Groups or Content Size Fitters in subtrees that change every frame.** Use them for one-time arrangement, then let values change without triggering layout.
5. **Update on events, never in `Update`.** The only per-frame UI work is local countdown text, throttled to when the displayed value changes.
6. **Text without allocation**: TextMeshPro `SetText` with numeric arguments, or cached strings; no string concatenation in recurring updates.
7. **Repeated items are pooled Widgets** ([UI Composition §4](../../Guidelines/UI_Composition.md#4-repeatable-items)); lists reuse instances instead of destroying and recreating them.
8. **World-space canvases are disabled outside interaction range** and when their realm is not the local player's.
9. **Sprites are atlased per screen group** so one canvas draws in few batches.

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
- UI docs still to be designed are listed in [_UI_Flow › Planned](../../GDD/05_UI/_UI_Flow.md#planned).
