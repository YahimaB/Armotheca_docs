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

Every screen reads state from the module that owns it and listens to that module's events; no game rules live here.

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
- **Containers:** `UiScope` holds the menus and the navigation, `GameUiScope` the interface of the running game ([Dependency_Injection › Scopes](../Core/Dependency_Injection.md#scopes)).
- **Prefabs:** `PF_UI_Root` (menus, popup, messages) and `PF_UI_Game` (HUD and in-game screens). Each has its container on its root.
- **Folders:** scripts and prefabs are sorted by feature, labels on 3D objects in `<Feature>/World/` ([UI Composition §2](../../Guidelines/UI_Composition.md#2-categories)).
- **Naming and hierarchy:** element vocabulary, GameObject names and layers per [UI Composition](../../Guidelines/UI_Composition.md).

---

## Architecture & Implementation Approaches

### Approach A: Views Find Their Module and Manage Themselves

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

**Pros**
- Views can be built and checked in a test scene with fake data.
- Presenters are testable in EditMode.
- Late joiners and re-opened interfaces show correct state by construction.
- Input routing cannot disagree with what is visible.

**Cons**
- Two classes per interface instead of one.
- Presenters must be disposed with their views or they leak subscriptions.
- The direct-binding exception needs discipline to stay small.

### Approach C: Injected Components and Services

**Key statements**
- A UI component is a `MonoBehaviour` that shows one thing. It gets the services it needs through `[Inject]` fields.
- A service is plain C#. It holds state that several components need, raises events and offers methods for player actions.
- The container that creates a UI prefab fills the fields of all its components, closed screens included, before any of them wakes up.
- The in-game interface is a prefab of its own, created when the local player's character exists, so its fields always have real services.
- One navigation service opens and closes screens and sets the input context.

**Pros**
- One class per interface, readable in one go.
- A large screen becomes several small prefabs that can be moved and restyled on their own.
- Late joiners and re-opened interfaces show correct state, because a component reads it whenever it is enabled.

**Cons**
- A component needs its container, so it cannot be shown in an empty test scene.
- Logic in a component cannot be tested in EditMode. It belongs in a service.

### Selected: Approach C

**Key decisions**
- Presenters (Approach B) mostly passed values along, and splitting a screen into small components solves the size problem they were meant to solve.
- Containers already give every service the right lifetime, so a component can ask for what it shows.
- State that parts share has one owner, a service, instead of parts that reference each other.

---

## Rules

1. **Two kinds of classes.**
   - **Service:** plain C#. Holds state that more than one place needs, raises events when it changes, has methods for player actions. Knows nothing about `GameObject`s or uGUI.
   - **UI component:** a `MonoBehaviour` on a prefab. Shows state and passes on clicks. No game rules; keeps only what nobody else needs, such as a running animation.
2. **Injection.** Components and services use private `[Inject]` fields. A UI prefab is created by the container that has the services it needs:

   | Interface | Container |
   | --- | --- |
   | Menus, lobby, settings, popup, messages | `UiScope` |
   | HUD, letters, ledger, pause, victory | `GameUiScope` |
   | Markers on 3D objects | The container of their scene (`AbstractInjectedView`, `AbstractInjectedNetworkBehaviour`) |

   If a component needs a service its container cannot see, the prefab is in the wrong container.
3. **Showing state.** Subscribe in `OnEnable` and refresh at once, unsubscribe in `OnDisable`; this keeps a component correct for late joiners and after re-opening. Refresh on events; use `Update` only for timers, animation and values without an event, and update countdown text only when the displayed value changes.
4. **What must react while hidden** stays active and hides a child named `Panel`, like `NoticePopup` and `InteractPrompt`.
5. **Player actions.** `AddListener` gets a method, never a lambda: `_leaveButton.onClick.AddListener(Leave)`. A click calls one service method. The component does not change its own display to match; it waits for the event, because the host may refuse.
6. **Size.** One component shows one thing. If it cannot be read in one go, split the prefab. Parts never reference each other sideways, they share a service.
7. **List rows do not inject.** The list calls `Show(data)` and the row raises `OnClicked`.
8. **Screens are opened by their class:** `_navigator.Open<LedgerScreen>()`. They read what they show from services; no caller instantiates a UI prefab itself. Only the navigator calls `SetOpen`. What the game opens is listed in one place, `GameScreens`; what the session opens in `SessionScreens`.
9. **Messages** go into the `MessageFeed`; a question that needs an answer goes through `NoticeService`. An announcer (`LetterAnnouncer`, `RealmAnnouncer`…) listens to one module and adds them.
10. **Text.** Simple text is built in the component through `GameTexts`. Formatting used in several places goes into a formatter (`LetterFormatter`).

```csharp
public class TreasuryPanel : MonoBehaviour
{
    [SerializeField] private TMP_Text _goldValue;

    [Inject] private ShopProgressionManager _progression;

    private void OnEnable()
    {
        _progression.OnCurrencyChanged += Refresh;
        Refresh();
    }

    private void OnDisable()
    {
        _progression.OnCurrencyChanged -= Refresh;
    }

    private void Refresh()
    {
        _goldValue.text = _progression.Gold.ToString();
    }
}
```

| Shared service | Container | Holds |
| --- | --- | --- |
| `UiNavigator` | `UiScope` | The open screens and the way back |
| `MessageFeed` | `UiScope` | Messages waiting for their turn |
| `NoticeService` | `UiScope` | The notice over everything else |
| `SessionConnector`, `LobbySearch` | `UiScope` | Hosting and joining; the lobbies found |
| `LetterSelection` | `GameUiScope` | The selected and the pinned letter of this player |
| `PlayerSurroundings` | `GameUiScope` | The realm around the player and its pressure |

---

## Navigation

Layers and sort orders are defined in [UI Composition §7](../../Guidelines/UI_Composition.md#7-layers-and-sort-order). On top of them, one navigation service (`UiNavigator`) owns what is open.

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
- **The service sets the input context** ([Presentation_Architecture §3](../Architectures/Presentation_Architecture.md#3-input)) when the top entry changes, so input routing cannot disagree with what is visible.
- **Application-level screens** (main menu, lobby, loading) are opened by the application flow ([Application_Architecture §4](../Architectures/Application_Architecture.md#4-application-state-machine)); gameplay code never opens them.
- **Pausing does not stop the simulation** in a session. A pause screen changes the local input context only; `Time.timeScale` is not used as a gameplay mechanism in a networked game.
- **World-space (diegetic) interfaces** are World Space canvases on their 3D objects and are not part of the layer stack. They are still opened and closed through the navigation service so that focus, input context and gamepad navigation behave like any other interface.

---

## uGUI Performance

1. **Split canvases by change frequency.** A change to one element rebuilds its whole canvas. Static frames, frequently changing values (timers, progress) and animated elements sit on separate nested canvases.
2. **Hide with the `Canvas` component, not `SetActive`.** Disabling the canvas stops drawing without destroying layout and mesh data; toggling the GameObject rebuilds everything on show.
3. **`Raycast Target` is off by default**, on only for elements that receive pointer input. World-space canvases get an event camera only while in use.
4. **No Layout Groups or Content Size Fitters in subtrees that change every frame.** Use them for one-time arrangement, then let values change without triggering layout.
5. **Text without allocation**: TextMeshPro `SetText` with numeric arguments, or cached strings; no string concatenation in recurring updates.
6. **Repeated items are pooled Widgets** ([UI Composition §4](../../Guidelines/UI_Composition.md#4-repeatable-items)); lists reuse instances instead of destroying and recreating them.
7. **World-space canvases are disabled outside interaction range** and when their realm is not the local player's.
8. **Sprites are atlased per screen group** so one canvas draws in few batches.

---

## Networking

Views run on every client and only read replicated state; actions go through the owning module's `[ServerRpc]` intents.

---

## Letter Commission Board

- **Board:** uGUI World Space Canvas on the board (TextMeshPro text, built-in uGUI navigation for gamepad).
- **Pinned-letter HUD widget:** uGUI Screen Space Overlay canvas.
- `LetterListPanel`, `LetterDossierPanel` and `PinnedLetterPanel` share `LetterSelection`, which listens to `OrderManager` ([_Orders_Module › Events](../Orders/_Orders_Module.md#events)).

## Assembly Bench

- uGUI World Space Canvas attached to the bench, TextMeshPro for all text, Animator/tweens for socket pulses and the hologram.
- The view only listens to `AssemblyBench` events ([_Crafting_Module › Events](../Crafting/_Crafting_Module.md#events)).

## Interaction Prompt

- `InteractPrompt` reads the current `InteractionPrompt` (target name, press option, hold option, each with its verb key and blocked-reason code) and continuous progress from `PlayerInteractor` ([_Interaction_Module › Events](../Interaction/_Interaction_Module.md#events)).

## Realm Pressure

- `PressureOverlay` reads the level from `PlayerSurroundings`; a level-up pulses through `OnPressureRose` and adds a message. Its audio cue is not built ([_Exploration_Module › Events](../Exploration/_Exploration_Module.md#events)).

---

## Open Technical Questions

-
