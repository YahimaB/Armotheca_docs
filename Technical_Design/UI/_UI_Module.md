---
id: _UI_Module
type: module
module: UI
namespace: Armotheca.UI
status: Draft
---

# UI Module

> **Design:** [_UI_Flow](../../GDD/05_UI/_UI_Flow.md) · **Map:** [_Module_Map](../_Module_Map.md) · **Overview:** [Technical Overview](../Technical_Overview.md) · **Composition:** [UI Composition](../../Guidelines/UI_Composition.md)

## Scope

Views only: every screen reads state from the module that owns it and listens to that module's events; no game rules live here.

| GDD doc | Implemented in |
| --- | --- |
| [UI_Letter_Commission_Board](../../GDD/05_UI/World/UI_Letter_Commission_Board.md) | [Letter Commission Board](#letter-commission-board) |
| [UI_Pinned_Letter](../../GDD/05_UI/Hud/UI_Pinned_Letter.md) | [Letter Commission Board](#letter-commission-board) |
| [UI_Assembly_Bench](../../GDD/05_UI/World/UI_Assembly_Bench.md) | [Assembly Bench](#assembly-bench) |
| [UI_Interaction_Prompt](../../GDD/05_UI/Hud/UI_Interaction_Prompt.md) | [Interaction Prompt](#interaction-prompt) |
| [UI_Realm_Pressure](../../GDD/05_UI/Hud/UI_Realm_Pressure.md) | [Realm Pressure](#realm-pressure) |

---

## Technical Specifications

- **Framework:** uGUI only, with TextMeshPro. Screen Space canvases for menus and HUD, World Space canvases for diegetic UI; UI Toolkit is not used ([Technical Overview §1](../Technical_Overview.md#1-technology-stack-decided)).
- **Navigation:** built-in uGUI navigation for gamepad.
- **Containers:** `UiScope` holds the menus and the navigation, `GameUiScope` the presenters of the running game ([Dependency_Injection › Scopes](../Core/Dependency_Injection.md#scopes)).
- **Naming and hierarchy:** element vocabulary, GameObject names and layers per [UI Composition](../../Guidelines/UI_Composition.md).

---

## Architecture & Implementation Approaches

### Approach A: Views Subscribe Directly to Module Events

**Key statements**
- Each view component references the component of the module it displays and handles its events itself.
- Formatting and display conditions live in the view.
- Each view opens and closes itself.

**Pros**
- Least code for a simple widget.
- Nothing between an event and the screen.

**Cons**
- Views reference gameplay components, so they cannot be opened or tested without a session.
- Formatting and conditions accumulate in `MonoBehaviour`s.
- Nothing owns what is open, what has focus and which input context is active.

### Approach B: Passive View with Presenter and a Navigation Service

**Key statements**
- A view is a `MonoBehaviour` that holds uGUI references, exposes setters for display data and raises C# events for gestures.
- A presenter is plain C#: it subscribes to module events, maps state to display data and turns gestures into module actions.
- A presenter reads current state once when created, then relies on events.
- One navigation service opens and closes screens, windows, popups and world-space interfaces and sets the input context.
- A widget that shows one value from one event, with no formatting or condition, may subscribe directly.
- Details: [Presentation_Architecture §3–5](../Architectures/Presentation_Architecture.md#3-ui-pattern).

**Pros**
- Views can be built and checked in a test scene with fake data.
- Presenters are testable in EditMode.
- Late joiners and re-opened interfaces show correct state by construction.
- Input routing cannot disagree with what is visible.

**Cons**
- Two classes per interface instead of one.
- Presenters must be disposed with their views or they leak subscriptions.
- The direct-binding exception needs discipline to stay small.

### Selected: Approach B

**Key decisions**
- The module holds views only; no game rules may live here (Scope).
- Most interfaces are diegetic and world-space, so focus and input context need one owner.
- Every interface must be correct for a late joiner, which requires pulling state on creation.
- Player-facing text must be produced in one layer so localisation can be added later.

---

## Networking

Views run on every client and only read replicated state; actions go through the owning module's `[ServerRpc]` intents.

---

## Letter Commission Board

- **Board:** uGUI World Space Canvas on the board (TextMeshPro text, built-in uGUI navigation for gamepad).
- **Pinned-letter HUD widget:** uGUI Screen Space Overlay canvas.
- Both views only listen to `OrderManager` events ([_Orders_Module › Events](../Orders/_Orders_Module.md#events)).

## Assembly Bench

- uGUI World Space Canvas attached to the bench, TextMeshPro for all text, Animator/tweens for socket pulses and the hologram.
- The view only listens to `AssemblyBench` events ([_Crafting_Module › Events](../Crafting/_Crafting_Module.md#events)).

## Interaction Prompt

- Reads the current `InteractionPrompt` (target name, press option, hold option, each with its verb key and blocked-reason code) and continuous progress through events from `PlayerInteractor` ([_Interaction_Module › Events](../Interaction/_Interaction_Module.md#events)).

## Realm Pressure

- Screen-edge distortion and the level-up audio cue react to `MobDirector.OnPressureLevelChanged` ([_Exploration_Module › Events](../Exploration/_Exploration_Module.md#events)).

---

## Open Technical Questions

-
