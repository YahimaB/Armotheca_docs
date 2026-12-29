---
id: _UI_Module
type: module
module: UI
namespace: Armotheca.UI
status: Draft
---

# UI Module

> **Design:** [_UI_Flow](../../GDD/05_UI/_UI_Flow.md) · **Map:** [_Module_Map](../_Module_Map.md) · **Overview:** [Technical Overview](../Technical_Overview.md) · **Composition:** [UI Composition](../../Guidelines/UI_Composition.md)

**Contents:** [Scope](#scope) · [Technical Specifications](#technical-specifications) · [Architecture & Implementation Approaches](#architecture--implementation-approaches) · [Rules](#rules) · [Navigation](#navigation) · [uGUI Performance](#ugui-performance) · [Networking](#networking) · [Letter Commission Board](#letter-commission-board) · [Assembly Bench](#assembly-bench) · [Interaction Prompt](#interaction-prompt) · [Realm Pressure](#realm-pressure) · [Weapon Slots](#weapon-slots) · [Weapon Modifiers](#weapon-modifiers) · [HUD Hints](#hud-hints) · [Backpack](#backpack) · [Building Menu](#building-menu) · [Station Output](#station-output) · [Technology Tree](#technology-tree) · [Door Forecast](#door-forecast) · [Rig State](#rig-state)

## Scope

| GDD doc | Implemented in |
| --- | --- |
| [UI_Letter_Commission_Board](../../GDD/05_UI/World/UI_Letter_Commission_Board.md) | [Letter Commission Board](#letter-commission-board) |
| [UI_Pinned_Letter](../../GDD/05_UI/Hud/UI_Pinned_Letter.md) | [Letter Commission Board](#letter-commission-board) |
| [UI_Assembly_Bench](../../GDD/05_UI/World/UI_Assembly_Bench.md) | [Assembly Bench](#assembly-bench) |
| [UI_Interaction_Prompt](../../GDD/05_UI/Hud/UI_Interaction_Prompt.md) | [Interaction Prompt](#interaction-prompt) |
| [UI_Realm_Pressure](../../GDD/05_UI/Hud/UI_Realm_Pressure.md) | [Realm Pressure](#realm-pressure) |
| [UI_Weapon_Slots](../../GDD/05_UI/Hud/UI_Weapon_Slots.md) | [Weapon Slots](#weapon-slots) |
| [UI_Hud_Hints](../../GDD/05_UI/Hud/UI_Hud_Hints.md) | [HUD Hints](#hud-hints) |
| [UI_Backpack](../../GDD/05_UI/Screens/UI_Backpack.md) | [Backpack](#backpack) |
| [UI_Building_Menu](../../GDD/05_UI/Screens/UI_Building_Menu.md) | [Building Menu](#building-menu) |
| [UI_Station_Output](../../GDD/05_UI/Screens/UI_Station_Output.md) | [Station Output](#station-output) |
| [UI_Technology_Tree](../../GDD/05_UI/Screens/UI_Technology_Tree.md) | [Technology Tree](#technology-tree) |
| [UI_Weapon_Modifiers](../../GDD/05_UI/Widgets/UI_Weapon_Modifiers.md) | [Weapon Modifiers](#weapon-modifiers) |
| [UI_Door_Forecast](../../GDD/05_UI/World/UI_Door_Forecast.md) | [Door Forecast](#door-forecast) |
| [UI_Rig_State](../../GDD/05_UI/World/UI_Rig_State.md) | [Rig State](#rig-state) |
| [UI_Void_Merchant](../../GDD/05_UI/Screens/UI_Void_Merchant.md) | [_Market_Module › Screen](../Market/_Market_Module.md#screen) |

---

## Technical Specifications

- **Prefabs:** `PF_UI_Root` (menus, popup, messages) and `PF_UI_Game` (HUD and in-game screens). Each has its container on its root.
- **Folders, element names and hierarchy:** [UI Composition](../../Guidelines/UI_Composition.md).

---

## Architecture & Implementation Approaches

### Selected: Approach C — Injected components and services

**Key statements**
- A UI component is a `MonoBehaviour` that shows one thing and gets the services it needs through `[Inject]` fields.
- A service is plain C#. It holds state that several components need, raises events and offers methods for player actions. Logic that needs an EditMode test belongs here, not in a component.
- The container that creates a UI prefab fills the fields of all its components, closed screens included, before any of them wakes up.
- The in-game interface is a prefab of its own, created when the local player's character exists, so its fields always have real services.
- One navigation service opens and closes screens and sets the input context.

**Key decisions**
- Splitting a screen into small components solves the size problem that presenters were meant to solve.
- Containers already give every service the right lifetime, so a component can ask for what it shows.
- State that parts share has one owner, a service, instead of parts that reference each other.

### Rejected

- **Approach A — Views find their module and manage themselves:** nothing owns what is open, what has focus and which input context is active, and formatting piles up in `MonoBehaviour`s.
- **Approach B — Passive view with presenter:** presenters mostly passed values along, at the cost of a second class per interface.

---

## Rules

1. **Two kinds of classes.**
   - **Service:** plain C#. Holds state that more than one place needs, raises events when it changes, has methods for player actions. Knows nothing about `GameObject`s or uGUI.
   - **UI component:** a `MonoBehaviour` on a prefab. Shows state and passes on clicks. No game rules; keeps only what nobody else needs, such as a running animation.
2. **Injection.** Components and services use private `[Inject]` fields. A UI prefab is created by the container that has the services it needs:

   | Interface | Container |
   | --- | --- |
   | Menus, lobby, settings, popup, messages | `UiScope` |
   | HUD, letters, technology tree, building, pause, victory | `GameUiScope` |
   | Markers on 3D objects | The container of their scene (`AbstractInjectedView`, `AbstractInjectedNetworkBehaviour`) |

   If a component needs a service its container cannot see, the prefab is in the wrong container.
3. **Showing state.** Subscribe in `OnEnable` and refresh at once, unsubscribe in `OnDisable`; this keeps a component correct for late joiners and after re-opening. Refresh on events; use `Update` only for timers, animation and values without an event, and update countdown text only when the displayed value changes.
4. **What must react while hidden** stays active and hides a child named `Panel`, like `NoticePopup` and `InteractPrompt`.
5. **Player actions.** `AddListener` gets a method, never a lambda: `_leaveButton.onClick.AddListener(Leave)`. A click calls one service method. The component does not change its own display to match; it waits for the event, because the host may refuse.
6. **Size.** One component shows one thing. If it cannot be read in one go, split the prefab. Parts never reference each other sideways, they share a service.
7. **List rows do not inject.** The list calls `Show(data)` and the row raises `OnClicked`.
8. **Screens are opened by their class:** `_navigator.Open<TechnologyTreeScreen>()`. They read what they show from services; no caller instantiates a UI prefab itself. Only the navigator calls `SetOpen`. What the game opens is listed in one place, `GameScreens`; what the session opens in `SessionScreens`.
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
| `MessageFeed` | `GameUiScope` | Messages waiting for their turn; it ends with the game, so none carry over into the next one |
| `NoticeService` | `UiScope` | The notice over everything else |
| `SelectionKeeper` | `UiScope` | The last selected element; gives the gamepad its selection back |
| `SessionConnector`, `LobbySearch` | `UiScope` | Hosting and joining; the lobbies found |
| `LetterSelection` | `GameUiScope` | The selected and the pinned letter of this player |
| `PlayerSurroundings` | `GameUiScope` | The realm around the player and its pressure, the rigs there |
| `ResearchSelection` | `GameUiScope` | The research selected in the tree |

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
- **The gamepad never loses its place.** Unity drops the selection when a button turns off. `SelectionKeeper` brings it back with the player's next step in a direction, never by itself: a press meant for the old button must not hit another one.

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

- The board is a World Space canvas on the 3D board; the pinned letter is on the Screen Space HUD.
- `LetterListPanel`, `LetterDossierPanel` and `PinnedLetterPanel` share `LetterSelection`, which listens to `OrderManager` ([_Orders_Module › Events](../Orders/_Orders_Module.md#events)).

## Assembly Bench

- World Space canvas attached to the bench; Animator or tweens for the socket pulses and the hologram.
- The view only listens to `AssemblyBench` events ([_Crafting_Module › Events](../Crafting/_Crafting_Module.md#events)).

## Interaction Prompt

- `InteractPrompt` reads the current `InteractionPrompt` from `PlayerInteractor` ([_Interaction_Module › Events](../Interaction/_Interaction_Module.md#events)): the target's name, the press and the hold, each with its verb key and blocked-reason code, and the options of the options button with their verb keys.
- **Press line:** its verb says whether the press takes or gives, and which item. The component does not work that out; the verb comes with the press.
- **Options line:** shown only while the target has an option that can be done now. With one option it names it, and the options button does it.
- **Options list:** with several options the button opens a short list at the prompt. It belongs to the prompt and is not a screen of `GameScreens`. Choosing a row passes the option's ID to `PlayerInteractor`; the list closes when the target changes.
- **Progress:** the bar reads `Progress01` of the current target, for a hold of interact and for an option that is held.

## Realm Pressure

- `PressureOverlay` reads the level from `PlayerSurroundings`; a level-up pulses through `OnPressureRose` and adds a message.

## Weapon Slots

- `PF_UI_WeaponSlots_Panel` holds two `PF_UI_Weapon_Slot` instances side by side; `WeaponSlotsPanel` fills them from the `WeaponSlots` of the local `PlayerInventory` ([_Inventory_Module › Player Inventory](../Inventory/_Inventory_Module.md#player-inventory)) on `SlotGroup.OnSlotChanged`. An empty slot names the kind it takes.
- The HUD and the backpack screen use the same panel. Its `_clickable` field is off on the HUD: the slot buttons are disabled, so gamepad navigation never reaches the HUD. In the backpack a click on a filled slot calls `PlayerInventory.StowWeapon`, which puts the weapon into the backpack.
- Each slot is a diamond: the frame and fill are turned 45°, the name is not. Over it stand its treatments in short (`TreatmentsText`: name and pips of Element and Action).
- **Interval:** in a realm the fill runs from the last attack to the next one: `PlayerCombat.ChargeOf(slot)` is 0 to 1, or null outside of a realm. `OnAttackShown` flashes the slot.

## Weapon Modifiers

- `PF_UI_Weapon_Modifiers_Widget` with `ModifierRow`: `Show(ItemValue)` and nothing else. It reads the marks through `AssembledWeapon` or `WeaponComponentData` and the names from `GameTexts`; it subscribes to nothing, its parent calls it again when the item changes.
- Pips come from `TreatmentRules.LifeLeft` and the timber's life. A loose component shows its treatments without pips.
- Parents: `ItemDetails` in the backpack, the bench's hologram, `WeaponSlotsPanel` (small variant without effect text), `WorldItem` and rack markers, the tree's preview.

## HUD Hints

- `PF_UI_HudHints_Panel` sits left of the treasury. Each hint is an icon (`UI_Icon_Backpack`, `UI_Icon_Build`, white sprites tinted by the Image) and a `HudHint`, which shows the binding of the action named in `_actionName` for the device in use.

## Backpack

- `BackpackScreen` opens through `GameScreens`: the `Backpack` action toggles it when no other screen is open. `GameplayInput` keeps `Backpack` and `Build` enabled while a screen has the pointer, so the same key closes it.
- The screen shows the two slot groups of the local `PlayerInventory` ([_Inventory_Module › Player Inventory](../Inventory/_Inventory_Module.md#player-inventory)): `WeaponSlotsPanel` the weapon slots, `BackpackGrid` the backpack.
- `BackpackGrid` instantiates one `PF_UI_Item_Slot` per slot of the `Backpack` (`SlotCount`) into a `GridLayoutGroup` of six columns and refreshes a slot on `SlotGroup.OnSlotChanged`. Where a clock runs, the slot counts down from `ItemValue.ClockEndsAt` by itself.
- **Choosing a weapon** in the grid calls `PlayerInventory.EquipWeapon`: it goes into its weapon slot, and a weapon that was there takes its place in the grid.
- **The drop action** on a filled backpack slot calls `PlayerInventory.Drop` for that slot. Its key and button are open ([UI_Backpack](../../GDD/05_UI/Screens/UI_Backpack.md#open-questions)).
- `ItemDetails` listens to the grid's and the weapon panel's `OnFocused` (pointer enter or selection) and shows the item's name and details.

## Building Menu

- `BuildingScreen` opens like the backpack, with the `Build` action. Its Build button calls `BuildPlan.Choose` ([_Automation_Module › Building](../Automation/_Automation_Module.md#building)) and closes the screen; it is dark with a reason unless the player stands on a building floor, the entry is available and the materials are there.
- `StationList` fills a `ScrollRect` with one `PF_UI_Station_Row` per `StationCatalog` entry ([_Processing_Module › Station Catalog](../Processing/_Processing_Module.md#station-catalog)), under a heading per tier, with stores and links after the station that brings them, and keeps the row the gamepad reaches in view. Choosing or selecting a row sets `StationSelection`, a `GameUiScope` service.
- `StationInfo` shows the selection's name, description and `StationDefinition.AcceptedInputs()`; a workpiece is named by its kind. `StationCost` shows the materials, red where the workshop's `WorkshopStorage` falls short.

## Station Output

- `StationOutputScreen` opens through `GameScreens` from the options button: the station's option to choose its work calls `StationChoice.Ask` for the acting player, whatever lies on the station and whatever the backpack holds. The screen keeps that station and closes if it is taken down or the player walks off.
- `OutputList` shows one `PF_UI_Output_Row` per recipe that `RecipeBook` lists for the station, in two groups: `Makes` for materials and components, `Works into a component` for modifiers. A row names the product and its units; pressing it calls `Workstation.RequestSetRecipe`.
- Every row can be chosen while the station does not work. A row whose recipe does not take what waits in the station's input slots is marked: choosing it puts those units out beside the station ([_Processing_Module](../Processing/_Processing_Module.md)). While a job runs, all rows are dark.

## Technology Tree

- `TechnologyTreeScreen` opens through `GameScreens` on `ArmouryLectern.OnOpened`.
- `TierList` fills a `ScrollRect` with eight `PF_UI_Tier_Row`s; each (`TierRowWidget`) spawns one `PF_UI_Research_Widget` per research of its tier from `ResearchCatalog`. Rows are built once and refreshed on `ResearchManager.OnChanged`.
- `ResearchInfo` and `ResearchCost` show `ResearchSelection`; `ResearchFormatter` puts it into words. What a station makes comes from its recipes; which weapon counts from the tier (a sword, or the three modifiers of the tier before).
- The Choose button of `ResearchCost` calls `ResearchManager.RequestChoose`.
- `ResearchAnnouncer` puts "chosen", "delivered" (with points) and "done" (with what it opens) into the `MessageFeed`.

## Door Forecast

- `DoorForecastMarker`, a World Space panel on the frame of each Magic Door, compares the door's `DoorForecast` and the treatments in the local player's weapon slots with what it shows four times a second and writes them into a `ForecastPanel` when they differ; `OnTurned` makes the panel flash. It is hidden for a door the team does not own.
- Colours of Elements come from `ElementPalette` in Core, the same colours the materials have; they do not follow the colour vision setting. The name always stands beside the colour.

## Rig State

- `RigMarker` over a rig reads `HarvestRig` (health, units sent, tick of the next unit). `BasketMarker` at a door's basket shows the raws in it, the most of them first, and how many rigs send.
- `RigArrow` on the HUD points to a rig of `PlayerSurroundings` that was hurt within the last three seconds and is off screen. It goes by the compass and not through the lens, because a rig behind the camera would come out mirrored.
