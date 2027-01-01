---
id: _UI_Module
type: module
module: UI
namespace: Armotheca.UI
status: Draft
---

# UI Module

> **Design:** [_UI_Flow](../../GDD/05_UI/_UI_Flow.md) · **Map:** [_Module_Map](../_Module_Map.md) · **Overview:** [Technical Overview](../Technical_Overview.md) · **Composition:** [UI Composition](../../Guidelines/UI_Composition.md)

**Contents:** [Scope](#scope) · [Technical Specifications](#technical-specifications) · [Architecture & Implementation Approaches](#architecture--implementation-approaches) · [Rules](#rules) · [Containers](#containers) · [Navigation](#navigation) · [uGUI Performance](#ugui-performance) · [Networking](#networking) · [Events](#events) · [Main Menu](#main-menu) · [Saved Workshops](#saved-workshops) · [Join and Lobby](#join-and-lobby) · [Settings and Controls](#settings-and-controls) · [Pause](#pause) · [Notice](#notice) · [Interaction Prompt](#interaction-prompt) · [Timing Bar](#timing-bar) · [Names of Units](#names-of-units) · [Backpack](#backpack) · [Weapon Slots](#weapon-slots) · [HUD Hints](#hud-hints) · [Player Name](#player-name) · [Options](#options) · [Storage](#storage) · [Station Window](#station-window) · [Station Marker](#station-marker) · [Building Menu](#building-menu) · [Letter Board](#letter-board) · [Pinned Letter](#pinned-letter) · [Mailbox Marker](#mailbox-marker) · [Technology Tree](#technology-tree) · [Merchant](#merchant) · [Treasury](#treasury) · [Messages](#messages) · [The Prefabs](#the-prefabs) · [Unity C# Reference Code](#unity-c-reference-code) · [Testing Notes](#testing-notes) · [Waits for Later Steps](#waits-for-later-steps)

## Scope

| GDD doc | Implemented in |
| --- | --- |
| [_UI_Flow](../../GDD/05_UI/_UI_Flow.md) | [Navigation](#navigation) |
| [UI_Main_Menu](../../GDD/05_UI/Screens/UI_Main_Menu.md) | [Main Menu](#main-menu) |
| [UI_Join](../../GDD/05_UI/Screens/UI_Join.md), [UI_Lobby](../../GDD/05_UI/Screens/UI_Lobby.md) | [Join and Lobby](#join-and-lobby) |
| [UI_Settings](../../GDD/05_UI/Screens/UI_Settings.md), [UI_Controls](../../GDD/05_UI/Screens/UI_Controls.md) | [Settings and Controls](#settings-and-controls) |
| [UI_Pause](../../GDD/05_UI/Screens/UI_Pause.md) | [Pause](#pause) |
| [UI_Notice](../../GDD/05_UI/Popups/UI_Notice.md) | [Notice](#notice) |
| [UI_Interaction_Prompt](../../GDD/05_UI/Hud/UI_Interaction_Prompt.md) | [Interaction Prompt](#interaction-prompt) |
| [UI_Backpack](../../GDD/05_UI/Screens/UI_Backpack.md) | [Backpack](#backpack) |
| [UI_Weapon_Slots](../../GDD/05_UI/Hud/UI_Weapon_Slots.md) | [Weapon Slots](#weapon-slots) |
| [UI_Hud_Hints](../../GDD/05_UI/Hud/UI_Hud_Hints.md) | [HUD Hints](#hud-hints) |
| [UI_Player_Name](../../GDD/05_UI/World/UI_Player_Name.md) | [Player Name](#player-name) |
| [UI_Options](../../GDD/05_UI/Screens/UI_Options.md) | [Options](#options) |
| [UI_Storage](../../GDD/05_UI/Screens/UI_Storage.md) | [Storage](#storage) |
| [UI_Station_Marker](../../GDD/05_UI/World/UI_Station_Marker.md) | [Station Marker](#station-marker) |
| [UI_Timing_Bar](../../GDD/05_UI/Hud/UI_Timing_Bar.md) | [Timing Bar](#timing-bar) |
| [UI_Station_Window](../../GDD/05_UI/Screens/UI_Station_Window.md), [UI_Assembly_Bench](../../GDD/05_UI/Screens/UI_Assembly_Bench.md) | [Station Window](#station-window) |
| [UI_Building_Menu](../../GDD/05_UI/Screens/UI_Building_Menu.md) | [Building Menu](#building-menu) |
| [UI_Letter_Commission_Board](../../GDD/05_UI/Screens/UI_Letter_Commission_Board.md) | [Letter Board](#letter-board) |
| [UI_Pinned_Letter](../../GDD/05_UI/Hud/UI_Pinned_Letter.md) | [Pinned Letter](#pinned-letter) |
| [UI_Mailbox_Marker](../../GDD/05_UI/World/UI_Mailbox_Marker.md) | [Mailbox Marker](#mailbox-marker) |
| [UI_Technology_Tree](../../GDD/05_UI/Screens/UI_Technology_Tree.md), [UI_Lectern_Marker](../../GDD/05_UI/World/UI_Lectern_Marker.md) | [Technology Tree](#technology-tree) |
| [UI_Void_Merchant](../../GDD/05_UI/Screens/UI_Void_Merchant.md), [UI_Merchant_Marker](../../GDD/05_UI/World/UI_Merchant_Marker.md) | [Merchant](#merchant) |
| [UI_Treasury](../../GDD/05_UI/Hud/UI_Treasury.md) | [Treasury](#treasury) |
| [UI_Messages](../../GDD/05_UI/Hud/UI_Messages.md) | [Messages](#messages) |
| [UI_Weapon_Modifiers](../../GDD/05_UI/Widgets/UI_Weapon_Modifiers.md), [M_Weapon_Naming](../../GDD/02_Systems/Crafting/M_Weapon_Naming.md) | [Names of Units](#names-of-units) |

---

## Technical Specifications

- **Prefabs:** `PF_UI_Root` (menus, lobby, settings, the notice) and `PF_UI_Game` (HUD and in-game screens). Each has its container on its root.
- **Canvases:** one per layer of [UI Composition §7](../../Guidelines/UI_Composition.md#7-layers-and-sort-order), scaled with the screen from 1920 × 1080.
- **Steering:** uGUI's `InputSystemUIInputModule` on its default actions (navigate, submit, click) moves through an interface with keyboard, mouse and gamepad. Going back and pausing are actions of our own ([Navigation](#navigation)).
- **Folders, element names and hierarchy:** [UI Composition](../../Guidelines/UI_Composition.md).

---

## Architecture & Implementation Approaches

### Selected: Approach C — Injected components and services

**Key statements**
- The interface is small components that get services through `[Inject]` fields, and plain services that hold what several components share ([Rules](#rules)).
- The in-game interface is a prefab of its own, created when the local player's character exists, so its fields always have real services ([Containers](#containers)).
- One navigation service opens and closes screens and sets the input context ([Navigation](#navigation)).

**Key decisions**
- Splitting a screen into small components solves the size problem that presenters were meant to solve.
- Containers already give every service the right lifetime, so a component can ask for what it shows.
- State that parts share has one owner, a service, instead of parts that reference each other.

### Rejected

- **Approach A — Views find their module and manage themselves:** nothing owns what is open, what has focus and which input context is active, and formatting piles up in `MonoBehaviour`s.
- **Approach B — Passive view with presenter:** presenters mostly passed values along, at the cost of a second class per interface.

---

## Rules

What every component and service of the interface keeps to.

- **Two kinds of classes.** A service is plain C#: it holds state that more than one place needs, raises events when it changes and has methods for player actions; it knows nothing of `GameObject`s or uGUI. A UI component is a `MonoBehaviour` on a prefab: it shows state and passes on clicks, has no game rules, and keeps only what nobody else needs.
- **Injection.** Components and services use private `[Inject]` fields. A UI prefab is created by the container that has the services it needs ([Containers](#containers)). If a component needs a service its container cannot see, the prefab is in the wrong container.
- **Showing state.** Subscribe in `OnEnable` and refresh at once, unsubscribe in `OnDisable`: this keeps a component right for late joiners and after reopening. Refresh on events. `Update` is for values without an event, and it sets nothing while the value is the one already shown.
- **What must react while hidden** stays active and hides a child named `Panel`, as `NoticePopup` and `InteractPrompt` do.
- **Player actions.** `AddListener` gets a method, never a lambda. A click calls one service method. The component does not change its own display to match; it waits for the event, because the host may refuse.
- **Size.** One component shows one thing. If it cannot be read in one go, split the prefab. Parts never reference each other sideways, they share a service.
- **List rows do not inject.** The list calls `Show(data)` and the row raises `OnClicked`.
- **Screens are opened by their class:** `_navigator.Open<SettingsScreen>()`. No caller instantiates a UI prefab itself, and only the navigator calls `SetOpen`. What the session opens is in one place, `SessionScreens`; what a running game opens in `GameScreens`.
- **A message the player must answer** goes through `NoticeService`.
- **Text.** A text that code sets comes from `GameTexts` by key; a caption that never changes is written into the prefab ([_Core_Module › Texts](../Core/_Core_Module.md#texts)).

The shared services, those of `UiScope` first:

| Service | Holds |
| --- | --- |
| `UiNavigator` | The open screens and the way back |
| `NoticeService` | The notice over everything else |
| `SelectionKeeper` | The last selected element; gives the keyboard and the gamepad their selection back |
| `SessionConnector`, `LobbySearch` | Hosting and joining behind a notice; the lobbies found |
| `SlotSelection`, of `GameUiScope` | The slot that is selected in the backpack screen, in the window of a target or on the letter board |
| `SlotExchange`, of `GameUiScope` | The storage or the station whose window is open, and what a move between it and the backpack would do |
| `LetterDesk`, of `GameUiScope` | The letter that is selected, and sending the selected weapon in answer to it |
| `PinnedLetter`, of `GameUiScope` | The letter this player has pinned |
| `BuildingDesk`, of `GameUiScope` | The station or storage that is selected in the building menu, and the ways onto the floor |
| `MessageFeed`, of `GameUiScope` | The messages that are shown now |

---

## Containers

The interface has two containers, because it has two lifetimes ([Dependency_Injection › Scopes](../Core/Dependency_Injection.md#scopes)).

| Interface | Container | Sees |
| --- | --- | --- |
| Menus, lobby, settings, controls, the notice | `UiScope` on `PF_UI_Root`, a child of the root scope. `PF_UI_Root` lies inside `PF_RootScope` and lives as long as the application | The application: session, lobby, settings, input |
| HUD, pause, and the screens a running game opens | `GameUiScope` on `PF_UI_Game`, a child of the local player's scope | The application, the session and the local player's own character |
| A label on a 3D object | The container of its scene, through `AbstractInjectedView` | The application and the session |

- **Both are `AbstractUiScope`s.** When one is built it injects every component below it and hands its screens to the navigator.
- **`GameUiOpener`** creates the in-game prefab when the local player's scope is bound ([Dependency_Injection](../Core/Dependency_Injection.md#binding-a-port-to-its-implementer)) and removes it when it is unbound. A container has one parent, and this one needs the game, so the opener makes it a child of the player's and registers in it the one object of the menus that both share: `UiNavigator`.
- **On removal** the opener takes the screens back from the navigator, turns the prefab off so that every component unsubscribes while its services still exist, and then disposes the container.

---

## Navigation

Layers and sort orders are defined in [UI Composition §7](../../Guidelines/UI_Composition.md#7-layers-and-sort-order). On top of them, one navigation service (`UiNavigator`) owns what is open.

Which screen leads to which is the design's: [_UI_Flow › Flow](../../GDD/05_UI/_UI_Flow.md#flow).

- **One screen at a time, with a way back.** `Open<T>` closes the current screen and puts the new one on top of a history; `Back` returns to the one before.
- **A ground screen** (`AbstractUiScreen.IsGround`) is one that nothing lies behind: the main menu and the lobby. `Back` does not close it; `Reset<T>` and `CloseAll` do.
- **The navigator sets the input context.** It pushes `Interface` with the first open screen and pops it with the last ([_Core_Module › Input](../Core/_Core_Module.md#input)), so input cannot disagree with what is visible. Behind a screen the character gets no input.
- **`SessionScreens`** follows the session: `Offline` resets to the main menu unless the menu or the join screen is open, `InLobby` resets to the lobby, `InGame` closes everything. It also shows the reason of `AppFlow.OnNotice` as a notice.
- **`BackKey`** reads `Interface/Back` and goes one screen back. It does nothing while a notice is shown; while a new button is awaited it only ends the waiting ([_Core_Module › Key Bindings](../Core/_Core_Module.md#key-bindings)); in a text field it first ends the typing.
- **`GameScreens`** reads `Player/Pause`, `Player/Backpack` and `Player/Build` and opens the pause screen, the backpack and the [building menu](#building-menu) in a running game, the list of options when `PlayerInteractor` asks for it, and the screen of a target when its local option is chosen: the window of a storage or a station, and the letter board. It asks nothing else: the map `Player` is off while any screen is open. The button that opened the backpack closes it through `Interface/Backpack`, the action of the same name in the map that is on behind a screen, and the building menu goes the same way. While the player builds, `Player/Build` ends that instead.
- **A screen that belongs to a target closes when the player loses the target.** `GameScreens` remembers which target it opened a screen for, and goes back when that is no longer `PlayerInteractor.Target`, which stays the same behind a screen for as long as it is in reach ([_Interaction_Module › The Three Inputs](../Interaction/_Interaction_Module.md#the-three-inputs)). So no such screen looks after that itself. The list of options has a rule of its own ([Options](#options)).
- **Pausing does not stop the simulation.** A pause screen changes the local input context only; `Time.timeScale` is no gameplay mechanism in a networked game.
- **The keyboard and the gamepad never lose their place.** Unity drops the selection when a button turns off or the player clicks beside every button. `SelectionKeeper` brings it back with the player's next step in a direction, never by itself: a press meant for the old button must not hit another one. It works only while a screen or a notice is open. A screen selects its first element when it opens, also when that was the last one selected before it closed.

---

## uGUI Performance

- **Split canvases by change frequency.** A change to one element rebuilds its whole canvas. A layer is a canvas; a part that changes every frame gets a nested one.
- **`Raycast Target` is off by default,** on only for elements that take pointer input. A world-space canvas has no raycaster unless it is used with the pointer.
- **No Layout Groups or Content Size Fitters in subtrees that change every frame.** They arrange once.
- **Repeated items are reused:** a list keeps its rows and turns off those it does not need.

---

## Networking

Views run on every peer and only read replicated state. Actions go through the owning module's services and intents: `SessionService`, `LobbyService.SetReady`, `PlayerInteractor`, `PlayerInventory`.

---

## Events

| Event | Raised when | Consumed by |
| --- | --- | --- |
| `NoticeService.OnChanged` | A notice is shown, replaced or closed | `NoticePopup` |
| `LobbySearch.OnChanged` | A search began or ended, or its result was cleared | `LobbyListPanel` |
| A row's `OnClicked` | The player pressed the row | Its list |
| `SlotSelection.OnChanged` | Another slot is selected, or its stack is another one | `DetailsValue`, `DropButton`, `MoveHint`, `LetterDesk`, and the panels of slots, which move the frame |
| `ItemSlot.OnClicked`, `OnSelected` | A slot was clicked or submitted; the keyboard or the gamepad came to it | Its panel |
| `ItemSlot.OnRightClicked`, `OnPointed` | A slot was clicked with the right button; the pointer moved over it | `ExchangePanel` |
| `LetterDesk.OnChanged` | Another letter is selected, the letters are others, or something else would be sent now | The parts of the letter board |
| `BuildingDesk.OnChanged` | Another station or storage is selected, or what stands or what the team has is something else | The parts of the building menu |
| `PinnedLetter.OnChanged` | Another letter is pinned or none, or the pinned one has got a piece | `PinnedLetterPanel`, `PinButton`, `LettersPanel` |
| `MessageFeed.OnChanged` | A message has come or gone | `MessagesPanel` |

What the interface consumes of other modules is in their Events tables: [_Core_Module](../Core/_Core_Module.md#events), [_Networking_Module](../Networking/_Networking_Module.md#events), [_Interaction_Module](../Interaction/_Interaction_Module.md#events), [_Inventory_Module](../Inventory/_Inventory_Module.md#events), [_Orders_Module](../Orders/_Orders_Module.md#events), [_Progression_Module](../Progression/_Progression_Module.md#events), [_Building_Module](../Building/_Building_Module.md#events).

---

## Main Menu

- `MainMenuScreen` writes the player's name into the user settings when the field is left ([_Core_Module › User Settings](../Core/_Core_Module.md#user-settings)). Its host button opens the saved workshops.

## Saved Workshops

What the screen shows and does: [UI_Saved_Workshops](../../GDD/05_UI/Screens/UI_Saved_Workshops.md). The files: [_Core_Module › Saving](../Core/_Core_Module.md#saving).

- **`SavedWorkshopsScreen`** has one `PlaceWidget` for each place, and looks at the files when it opens (`SaveStore.Look`). Playing hands the number of the place to `SessionConnector`, which hosts.
- **`DeleteButton`** deletes with the second press, and takes the question back when the selection leaves it.
- **`SaveWords`** has the words; `SaveAnnouncer` tells the host in the game that the save before the last was loaded, or that the disk does not take one.

## Join and Lobby

- **`SessionConnector`** hosts or joins behind a notice whose button cancels the token of `SessionService.HostAsync` or `JoinAsync`. It shows nothing after the call: success ends in the lobby or the game, where `SessionScreens` closes the notice, and a failure comes back through `AppFlow.OnNotice` as every end of a session does. The one result without that event is an attempt refused because another one runs, which only a build started with `-host` or `-join` can cause; the notice then stays until that attempt ends.
- **`LobbySearch`** asks `ILobbyProvider` for the lobbies of the local network ([_Networking_Module › Finding a Lobby](../Networking/_Networking_Module.md#finding-a-lobby)). The last result stays until the new one is there; `Clear` forgets it and stops a running search. A search that cannot be carried out ends too: it leaves nothing found, sets `HasFailed` and logs the cause once, and `LobbyListPanel` then shows the text `join.search_failed` in place of "nothing found". The next search clears it.
- **`JoinScreen`** joins at the game port of `NetworkSettings` and keeps the address in the user settings. Its `LobbyListPanel` searches whenever it appears; a row can be pressed while `LobbyInfo.CanJoin` says so.
- **`LobbyScreen`** shows `LobbyService` and the session's state. `LobbyService.CanStart` is the host's rule ([_Networking_Module › The Lobby](../Networking/_Networking_Module.md#the-lobby)). Its `LobbyMembersPanel` creates one `PlayerWidget` per place of the session once and fills them from `LobbyService.Members`.

## Settings and Controls

- **`AbstractSettingsPanel`** is the base of the three panels of `SettingsScreen`: it shows the current `UserSettings` on `OnChanged` and writes every change at once through `UserSettingsService.Change`. A control is set without notifying, so showing a value never writes it back.
- **`ControlsScreen`** creates one `BindingWidget` per slot of `InputBindings` ([_Core_Module › Key Bindings](../Core/_Core_Module.md#key-bindings)) and refreshes them on `InputBindings.OnChanged`. While a row waits its hint tells `InputBindings.Refusal`, with a text for each reason. Leaving the screen cancels a waiting for a button.

## Pause

- `PauseScreen` is a screen of the in-game prefab, so it exists only in a running game. The settings screen it opens is the one of the menus, on top of it.

## Notice

- **`NoticeService`** holds one `Notice` or none: a message, the caption of its button and what the button does. `ShowReason(key)` shows the text of a key with an OK button.
- **`NoticePopup`** stays active and shows its panel while there is a notice. Its background covers the screen on a higher canvas, so nothing below takes the pointer; its button navigates nowhere, so the selection stays on it; and it gives the selection back to where it was when the notice closes.
- A notice exists in the menus only: when the lobby or the game opens, `SessionScreens` closes it.

## Interaction Prompt

- **`InteractPrompt`** reads `PlayerInteractor.Prompt` ([_Interaction_Module › Targeting](../Interaction/_Interaction_Module.md#targeting)) and writes its lines on two events only: `OnPromptChanged`, and `ButtonNames.OnChanged` for a changed button or another device ([_Core_Module › Key Bindings](../Core/_Core_Module.md#key-bindings)). The formats, verbs and reasons are keys of `GameTexts`.
- **A line names what its option is about:** the item after the verb, and behind it the number of units where a hold or the options button would take more than one ([_Interaction_Module › Moving Units](../Interaction/_Interaction_Module.md#moving-units)).
- **Its bar** shows `PlayerInteractor.Progress01`, the progress of the hold at the target, once per frame. `ProgressBar.Show` sets the fill only when the value differs from the one shown; the station marker has the same bar. A bar has a canvas of its own. A guest's bar moves in the steps the progress is sent in.

## Timing Bar

What it shows: [UI_Timing_Bar](../../GDD/05_UI/Hud/UI_Timing_Bar.md).

- **`TimingBar`** stands on the HUD. Once per frame it puts its cursor at `PlayerInteractor.StrikeHeight01`, which is counted on this machine ([_Interaction_Module › Struck Holds](../Interaction/_Interaction_Module.md#struck-holds)), and is hidden a moment after that is null, so that the result can be read.
- **The zones** come from `ProcessingSettings`, once when it appears. The number of the strike and the last result are read from the target, a `Workstation`, and written when they change.
- **The progress bar of the prompt** stays hidden meanwhile, because a struck hold has no progress that others see.

## Names of Units

What they are: [M_Weapon_Naming](../../GDD/02_Systems/Crafting/M_Weapon_Naming.md), [UI_Weapon_Modifiers](../../GDD/05_UI/Widgets/UI_Weapon_Modifiers.md).

- **`ItemWords.NameOf(unit)`** is the one place that names a unit. A plain unit has its text; a component and a Turned Shaft put the word of their stock before it; a weapon puts both stocks before it, the word of its Element at the front and its Action at the end. The formats are texts.
- **Whoever names a unit has the unit,** not a key: an option of a target carries it ([_Interaction_Module › Moving Units](../Interaction/_Interaction_Module.md#moving-units)).
- **`ItemWords.DetailsOf`** adds for a component and a weapon the Quality with its tier, the Base Damage, the modifiers with their groups, and for a weapon with a treatment how long it lasts. The numbers come from Crafting's rules.
- **`ItemWords.ModifiersOf(unit)`** is the short list under the weapon in its slot, on the HUD and in the backpack.

## Backpack

- **`BackpackScreen`** is a screen of the in-game prefab. It reads the local player's `PlayerInventory` ([_Inventory_Module › Player Inventory](../Inventory/_Inventory_Module.md#player-inventory)) and changes nothing itself: every action is an intent, and the screen shows what comes back.
- **`ItemSlot`** shows one stack ([UI_Backpack › Elements](../../GDD/05_UI/Screens/UI_Backpack.md#elements)). It is a button with a frame of its own for the selected slot, because the selection of uGUI goes on to another button when that is clicked. A slot that cannot be chosen, as on the HUD, has no frame. It does not inject: its panel calls `Show` and hears its events.
- **A panel per inventory** (`AbstractSlotsPanel`): whenever it appears it shows one `ItemSlot` for every slot of its `SlotInventory`, makes those that are missing and turns off those it does not need, so the number of slots is the inventory's. It does so again when the inventory grows (`OnSlotCountChanged`), also while it is open. It refreshes a single one on `SlotInventory.OnSlotChanged`. `BackpackPanel` asks for `EquipWeapon` when a slot is chosen; `WeaponSlotsPanel` asks for `StowWeapon`. The host does nothing where there is nothing to do.
- **Selecting and choosing** ([UI_Backpack › Input](../../GDD/05_UI/Screens/UI_Backpack.md#input--navigation)) is one rule of the panel for a click and a submit alike: it chooses the slot that is selected already and selects any other. A press of the pointer is not told as a selection, though uGUI selects a button when the pointer goes down on it: the rule needs what was selected before the click.
- **`SlotSelection`** is the one selected slot, which the panels set and show and the details and the drop read. It is not the selection of uGUI, so it stays while the player is on a button. When the screen opens it is on the first slot of the backpack.
- **`DetailsValue`** writes what `ItemWords` says about the selected stack. It writes on `SlotSelection.OnChanged`, and while a clock runs whenever another second is left.
- **`DropButton`** reads `Interface/Drop` while the screen is open, tells a tap from a hold with Interaction's `TapOrHold` and the tap time of `InteractionSettings`, and asks for the drop ([UI_Backpack › Input](../../GDD/05_UI/Screens/UI_Backpack.md#input--navigation)). It cannot be pressed while there is nothing to drop (`SlotSelection.CanDrop`).
- **`ItemWords`** is a static class with every word about a unit or a stack, each from `GameTexts`, so that no component builds a text from the name of an enum.

## Weapon Slots

- **`WeaponSlotsPanel`** is the panel of the backpack screen once more, in `PF_UI_WeaponSlots_Panel` on the HUD. A `CanvasGroup` on that prefab lets nothing through, so the same component is display only there.
- **The kind a slot takes** is a text by the number of the slot (`weapon_slot.1`, `weapon_slot.2`). A test holds the texts to the item filters of the two slots.

## HUD Hints

- **`BackpackHint`** writes the button of `Player/Backpack` and its caption with the format of the prompt, and refreshes on `ButtonNames.OnChanged`.
- **`BuildingHint`** does the same for the buttons of building, and follows the `PiecePlacer` and the `HelperTender` too.

## Player Name

- **`PlayerNameMarker`** is an `AbstractInjectedView` on a world-space canvas of `PF_Player`. It takes the name and the colour index of its character's owner from `LobbyService.Members` and the colour from `UiPalette.PlayerColor`, and shows nothing on the own character.
- It refreshes on `LobbyService.OnChanged` and when the character gets its owner (`NetworkPlayer.OnPlayerIdChanged`), and turns to the camera when the camera has moved (`AbstractMarker`). It has no update of its own.

## Options

What the list shows and does: [UI_Options](../../GDD/05_UI/Screens/UI_Options.md).

- **`OptionsScreen`** is a screen of the in-game prefab, with one `OptionWidget` for each entry of `PlayerInteractor.Options` ([_Interaction_Module › The Three Inputs](../Interaction/_Interaction_Module.md#the-three-inputs)). It refreshes on `OnPromptChanged`. The entries are empty also when the target is gone or out of reach, so the screen asks for nothing else before it closes.
- **The list closes before the choice is sent** (`PlayerInteractor.Choose`), because an option may open a screen of its own.
- **The selection follows the ID of the option, not the row.** If that option is gone nothing is selected, so a press that was meant for it does no other.
- **`OptionWords`** writes the words of an option for the prompt and for the list. What goes into a work of a station stands in the details of its row, from `StationWords`, and where the line of a helper leads, from `HelperWords`.

## Storage

What the window shows and does: [UI_Storage](../../GDD/05_UI/Screens/UI_Storage.md).

- **`StorageScreen`** is a screen of the in-game prefab; what it does is in its base `AbstractExchangeScreen`, which the [window of a station](#station-window) shares. `GameScreens` hands the storage to `SlotExchange` and opens the screen. It reads the options button, which moves one unit of the selected slot. It closes when the storage is out of reach ([Navigation](#navigation)).
- **`SlotExchange`** knows the two sides, the slots of the storage and those of the backpack. It answers for a slot of either how many units would go over (`CountFitting`) and why none would (`RefusalFor`), and asks for a move with `PlayerInteractor.Move`. It reads the unit that is sent along at that moment.
- **`ExchangePanel`** is an `AbstractSlotsPanel` and stands in the window twice, once for each side. A click chooses at once there (`ChoosesAtOnce`), whether the slot was selected or not.
- **The pointer selects by moving, not by lying there:** the window opens under a pointer that was hidden until then, and it must not take the selection from a player with a gamepad. Unity's input module reports a move when a locked pointer is shown again, so `ItemSlot` asks the device whether it moved.
- **Whether a stack can move** depends on the room on the other side, so a change there refreshes every slot of the panel, and one on its own side only that slot.
- **`MoveHint`** writes what the two buttons would do with the selected stack, or the reason why nothing moves. It names the options button by `ButtonNames`; the click and the submit button are fixed and stand in `GameTexts`.
- **`ItemSlot`, `SlotSelection` and `DetailsValue`** are those of the [backpack](#backpack).

## Station Window

What the window shows and does: [UI_Station_Window](../../GDD/05_UI/Screens/UI_Station_Window.md), and at the bench [UI_Assembly_Bench](../../GDD/05_UI/Screens/UI_Assembly_Bench.md).

- **`StationScreen`** is the one window for every station that has one ([_Processing_Module › Windows](../Processing/_Processing_Module.md#windows)). It is the window of a storage with other slots on the left: both screens derive from `AbstractExchangeScreen`, and share `SlotExchange`, `ExchangePanel` and `MoveHint` ([Storage](#storage)). `StationPanel` is an `ExchangePanel` that says over each slot what it is for, in the words of `StationWords.KindOf`.
- **What a station takes follows its work.** Its input tells when that changes ([_Processing_Module › Windows](../Processing/_Processing_Module.md#windows)), and the panels, the hint and the preview listen to it as they do to the slots.
- **`StationPreview`** writes the unit of `Workstation.Preview`, or why the modifier does not go in.

## Station Marker

- **`StationMarker`** hangs in every station prefab and shows what [UI_Station_Marker](../../GDD/05_UI/World/UI_Station_Marker.md) lists. It compares once per frame and writes only what has changed ([_Processing_Module › Events](../Processing/_Processing_Module.md#events)).
- **`StationWords`** has every word about a station and its works, for the marker and for the list of options.
- **`AbstractMarker`** is the base of a label on something in the world: it turns to the camera when the camera has moved. The name above a teammate and the marker of the mailbox derive from it too.

## Building Menu

What it shows and does: [UI_Building_Menu](../../GDD/05_UI/Screens/UI_Building_Menu.md). What happens after it on the floor: [_Building_Module › Placing](../Building/_Building_Module.md#placing).

- **`BuildingDesk`** has the selected `PieceDefinition`, which it keeps when the menu closes, and what the team has for a price. `Build` and `Rearrange` close the menu and hand over to the `PiecePlacer`, `TendHelpers` to the `HelperTender` ([_Transport_Module › The Helpers Mode](../Transport/_Transport_Module.md#the-helpers-mode)).
- **`PiecesPanel`** has one `PieceWidget` for each piece of the catalog but those of a tier that is not in the game. What is not researched is dark, and the price says what is missing. The submit button on a row goes on to `BuildButton`, if that can be pressed. `PiecePanel` shows the selected piece.
- **`BuildingWords`** has the words: what a station makes, from its works in the words of its marker, the lines of the price, and a refusal of the host in the words of the prompt.
- **Nothing moves until the button that opened the menu is let go.** On a gamepad it is a direction of the D-pad, and the menu would open one row farther (`BuildingScreen`).
- **`BuildingAnnouncer`** tells in messages what the host refused, of a line that it did not lay, and of powder beside a fire.

## Letter Board

What the screen shows and does: [UI_Letter_Commission_Board](../../GDD/05_UI/Screens/UI_Letter_Commission_Board.md). The letters: [_Orders_Module › Letters](../Orders/_Orders_Module.md#letters).

- **`LetterDesk`** is the one selected letter, which the list, the letter in the middle and the send button share. When that letter is gone none is selected until the player picks one, or the board is opened again. It knows whether something can be sent, a letter and a weapon of the backpack that was not sent for this letter just now, and sends it (`PlayerInteractor.HandOver`, [_Interaction_Module › Handing Over](../Interaction/_Interaction_Module.md#handing-over)). It does not judge the weapon: nobody tells the player before.
- **`LettersPanel`** has one `LetterWidget` for each letter, `LetterPanel` shows the selected one in full. The time left is counted from the clock, and written when another second is left.
- **`WeaponChoicePanel`** is an `AbstractSlotsPanel` over the backpack that dims what is no weapon. Choosing a slot goes on to a button, here `SendButton`, the only thing that sends. The [technology tree](#technology-tree) has the same panel. `ItemSlot`, `SlotSelection` and `DetailsValue` are those of the [backpack](#backpack).
- **`SendResult`** shows the last `LetterOutcome` that came of a weapon of this player.
- **`LetterWords`** has every word about a letter, a criterion and an outcome, for the board and for the messages.

## Pinned Letter

What it shows: [UI_Pinned_Letter](../../GDD/05_UI/Hud/UI_Pinned_Letter.md).

- **`PinnedLetter`** is the letter that this player has pinned, or none. It forgets one that has left the board. Nothing of it is sent: it is a note on this machine.
- **`PinButton`** on the letter board toggles it for the selected letter, by click and with the options button. `AbstractOptionsButton` is the base of such a button, and of the `ChooseButton` at the lectern: it follows the options button and names it in its caption.
- **`PinnedLetterPanel`** shows it on the HUD, with the words of `LetterWords`, and hides its child `Panel` while none is pinned. The time left is a `Countdown`, as in the list of letters. It writes only when another second is left, and whoever shows it hands it the clock, the end and the words, because a part of a list row does not inject.

## Mailbox Marker

- **`MailboxMarker`** is an `AbstractMarker` above the mailbox, and refreshes on `LetterBoard.OnChanged`.

## Technology Tree

What the window shows and does: [UI_Technology_Tree](../../GDD/05_UI/Screens/UI_Technology_Tree.md), and above the lectern [UI_Lectern_Marker](../../GDD/05_UI/World/UI_Lectern_Marker.md). What it shows: [_Progression_Module › Research](../Progression/_Progression_Module.md#research).

- **`ResearchDesk`** is what the parts of the window share, as `LetterDesk` is at the letter board: the selected research, whether it can be chosen and whether the selected weapon can be given, and both intents. The weapon goes with the research that the player sees as chosen, so it never pays for another one.
- **`TreePanel`** has one `TierWidget` for each tier that is in the game, and that one `ResearchWidget` for each of its researches. `ResearchPanel` shows the selected one.
- **Unlike at the letter board** the window judges the weapon beforehand: `WorthValue` asks the `ResearchTree`, as the host does.
- **`ResearchWords`** has every word about a research, for the window, the marker and the messages of `ResearchAnnouncer`.
- **Plain signs:** the default font has neither a star nor a check mark.
- **The weapons given for a research** are named in `ResearchPanel`, the last few of them and how many more.

## Merchant

What the window shows and does: [UI_Void_Merchant](../../GDD/05_UI/Screens/UI_Void_Merchant.md), and above the stall [UI_Merchant_Marker](../../GDD/05_UI/World/UI_Merchant_Marker.md). What is offered: [_Progression_Module › The Merchant](../Progression/_Progression_Module.md#the-merchant).

- **`OffersPanel`** has one `OfferWidget` for each place of the `Stall`, which is off while the place is empty. So none ever turns into another offer under a player's finger; when the selected one goes, nothing is selected.
- **Changes are shown together** with the next frame: a delivery changes many places one after the other, and a purchase the gold, the backpack and a place.
- **An offer that cannot be bought** is dimmed and can still be selected, so the keyboard keeps its place when the gold runs out.
- **The time until new goods come** is a `Countdown` in the window and on the marker. The end is asked for again and again, because each delivery moves it.
- **`MerchantWords`** has every word about an offer, `MerchantAnnouncer` tells what `VoidMerchant.OnOutcome` reports.

## Treasury

- **`GoldValue`** and **`ReputationValue`** each show one number of the `Treasury` ([_Progression_Module](../Progression/_Progression_Module.md#the-treasury)) and refresh on `Treasury.OnChanged`. Both stand on the HUD, the reputation also in the header of the letter board.

## Messages

- **`MessageFeed`** holds the messages that are shown (`Message`: a text, a colour and when it ends), and takes each away after its time. Whoever has something to tell adds to it.
- **`MessagesPanel`** shows them on `Notification_Layer`, over every screen, with one `MessageToast` for each.
- **`LetterAnnouncer`** tells what `LetterBoard.OnOutcome` reports.

---

## The Prefabs

Every prefab of the interface is written by an editor script, `Scripts/Editor/Ui/PlainUiBuilder.cs` (menu **Armotheca › Build › Plain UI**): flat panels, the default font, no sprites. A prefab is never edited by hand, because the script writes over it.

- **Why a script that is kept,** when the rest of the generator is not back: on `master` the generator only put together screens that were made by hand with art. Here a screen is a few lines, every later step adds its own, and prefabs with this many references cannot be reviewed as files.
- **It nests anew on every run:** `PF_UI_Root` into `PF_RootScope`, the name marker into `PF_Player`, the station marker into every station and the mailbox marker into the mailbox. A prefab that is written again gets new internal IDs.

| Prefab | Holds |
| --- | --- |
| `Prefabs/UI/PF_UI_Root` | `UiScope`, `UiInstaller`; the event system; `Screen_Layer` with the main menu, the saved workshops, join, lobby, settings and controls screens; `Popup_Layer` with the notice. Nested in `PF_RootScope` |
| `Prefabs/UI/PF_UI_Game` | `GameUiScope`, `GameUiInstaller`; `Hud_Layer` with the interaction prompt, the timing bar, the weapon slots, the hints of the backpack and of building, the treasury and the pinned letter; `Screen_Layer` with the pause screen, the backpack, the list of options, the windows of a storage and a station, the letter board, the technology tree, the merchant and the building menu; `Notification_Layer` with the messages |
| One per screen, row and widget, in `Prefabs/UI/<Feature>` | The components of the sections above. Their paths are in `Editor/Ui/UiPaths.cs` |
| `Prefabs/UI/Lobby/World/PF_UI_PlayerName_Marker` | The name marker, nested in `PF_Player` |
| `Prefabs/UI/Stations/World/PF_UI_Station_Marker` | The station marker, nested in every prefab of `Prefabs/Stations` |
| `Prefabs/UI/Letters/World/PF_UI_Mailbox_Marker` | The mailbox marker, nested in `PF_Shop_Mailbox` |
| `Prefabs/UI/Progression/World`, `Prefabs/UI/Merchant/World` | The markers of the lectern and of the stall, nested in `PF_Shop_Lectern` and `PF_Shop_VoidMerchant` |

### Adding a Screen

1. **The class** in `Scripts/UI/<Feature>/`, derived from `AbstractUiScreen`, with its parts as small components ([Rules](#rules)).
2. **Its method** in `Editor/Ui/PlainScreens.cs`, or in the class of its feature beside it (`PlainSlots`, `PlainLetters`), and its line in `PlainUiBuilder.Build`.
3. **Its place** in one of the two roots: `PF_UI_Root` for a screen of the menus, `PF_UI_Game` for one a running game opens. The root's container lists it.
4. **Who opens it:** another screen's button, `SessionScreens` for a state of the session, `GameScreens` for something the game asks for.
5. **Its texts:** keys in `GameTexts` for what code sets, captions in the builder for what never changes.
6. **Run the menu item,** and write the screen's `UI_` doc and its section here.

---

## Unity C# Reference Code

The bases of `Assets/_Project/Scripts/UI` that a screen and a UI prefab derive from, as they are built.

```csharp
// UI/Common/AbstractUiScreen.cs
using UnityEngine;
using UnityEngine.EventSystems;
using UnityEngine.UI;

namespace Armotheca.UI
{
    /// <summary>Base of every screen. Only the navigator opens and closes it; opening gives the keyboard and the gamepad a first element.</summary>
    public abstract class AbstractUiScreen : MonoBehaviour
    {
        /// <summary>Nothing lies behind it: going back does not close it.</summary>
        public virtual bool IsGround => false;

        [SerializeField] private Selectable _firstSelected;

        /// <summary>Asked after OnEnable, when the screen shows what it shows.</summary>
        protected virtual Selectable FirstSelected => _firstSelected;

        public void SetOpen(bool open)
        {
            gameObject.SetActive(open);
            if (open && EventSystem.current)
            {
                EventSystem.current.SetSelectedGameObject(null); // else an element that was the last one when the screen closed hears nothing
                EventSystem.current.SetSelectedGameObject(FirstSelected.gameObject);
            }
        }
    }
}
```

```csharp
// UI/Common/AbstractUiScope.cs
using System.Collections.Generic;
using Armotheca.Core;
using UnityEngine;
using VContainer;
using VContainer.Unity;

namespace Armotheca.UI
{
    /// <summary>
    /// A container that sits on a UI prefab and fills the [Inject] fields of every component below it, closed screens
    /// included. Being on the root, it is built before any of them wakes up.
    /// </summary>
    public abstract class AbstractUiScope : AbstractModuleScope
    {
        public IReadOnlyList<AbstractUiScreen> Screens => _screens;

        [SerializeField] [Tooltip("Every screen of this prefab. The navigator opens them by their class.")]
        private AbstractUiScreen[] _screens = { };

        protected override void Configure(IContainerBuilder builder)
        {
            base.Configure(builder);
            builder.RegisterBuildCallback(container =>
                {
                    container.InjectGameObject(gameObject);
                    container.Resolve<UiNavigator>().Add(_screens);
                }
            );
        }
    }
}
```

The other files, with their path from `Assets/_Project/Scripts`; the sections above say what each does:

| File | What it holds |
| --- | --- |
| `UI/Common/UiScope.cs`, `GameUiScope.cs` | The two containers of the interface; they add nothing to their base |
| `UI/Common/UiInstaller.cs` | Registers in `UiScope`: the navigator, the notice service, the connector, the lobby search, and the entry points `SessionScreens`, `BackKey`, `SelectionKeeper` and `GameUiOpener` |
| `UI/Common/GameUiInstaller.cs` | Registers in `GameUiScope`: `GameScreens`, what the parts of a screen share (`SlotSelection`, `SlotExchange`, the desks, `PinnedLetter`), `MessageFeed`, and the announcers that write into it |
| `UI/Common/GameUiOpener.cs` | Creates and removes `PF_UI_Game` with the local player's scope |
| `UI/Common/UiNavigator.cs` | The open screens, the way back, the ground screen, the input context |
| `UI/Common/SessionScreens.cs` | Opens the screen of the session's state and shows why a session ended |
| `UI/Common/GameScreens.cs` | The pause button, the buttons of the backpack and of building that open and close, the list of options and the screens of targets |
| `UI/Common/AbstractPickWidget.cs`, `SelectableExtensions.cs` | The base of a list row that is picked, and selecting a button that can be pressed |
| `UI/Common/ListRows.cs` | Makes the rows a list is short of and switches off those it does not need |
| `UI/Common/MessageFeed.cs`, `Message.cs` | The messages that are shown now, and one of them |
| `UI/Common/MessagesPanel.cs`, `MessageToast.cs` | Their view, and one row of it |
| `UI/Common/BackKey.cs` | The back button |
| `UI/Common/SelectionKeeper.cs` | Gives the keyboard and the gamepad their selection back |
| `UI/Common/Notice.cs`, `NoticeService.cs`, `NoticePopup.cs` | The notice: its data, its holder and its view |
| `UI/Common/UiPalette.cs` | The colours code uses: dimmed, accent, positive and the four player colours |
| `UI/MainMenu/MainMenuScreen.cs` | The main menu |
| `UI/Saves/SavedWorkshopsScreen.cs`, `PlaceWidget.cs`, `DeleteButton.cs` | The screen of the saved workshops, one place, and the button that asks first |
| `UI/Saves/SaveWords.cs`, `SaveAnnouncer.cs` | The words about a saved workshop, and the messages about saving |
| `UI/Lobby/SessionConnector.cs`, `LobbySearch.cs` | Hosting and joining behind a notice; the search |
| `UI/Lobby/JoinScreen.cs`, `LobbyListPanel.cs`, `LobbyWidget.cs` | The join screen, its list of lobbies and one row of it |
| `UI/Lobby/LobbyScreen.cs`, `LobbyMembersPanel.cs`, `PlayerWidget.cs` | The lobby screen, its member list and one row of it |
| `UI/Lobby/World/PlayerNameMarker.cs` | The name above a teammate |
| `UI/Settings/SettingsScreen.cs`, `AbstractSettingsPanel.cs`, `AudioSettingsPanel.cs`, `PlaySettingsPanel.cs`, `DisplaySettingsPanel.cs` | The settings screen and its three panels |
| `UI/Settings/ControlsScreen.cs`, `BindingWidget.cs` | The controls screen and one row of it |
| `UI/Pause/PauseScreen.cs` | The pause screen |
| `UI/Hud/InteractPrompt.cs` | The interaction prompt |
| `UI/Hud/TimingBar.cs` | The bar of a struck hold: its zones, the cursor, the last strike |
| `UI/Common/ProgressBar.cs` | A bar that shows how far something is, for the prompt and the station marker |
| `UI/Hud/WeaponSlotsPanel.cs`, `BackpackHint.cs` | The weapon slots, on the HUD and in the backpack; the hint of the backpack button |
| `UI/Hud/ButtonLine.cs` | A line that names a button and what it does, for the prompt and the hint |
| `UI/Slots/AbstractSlotsPanel.cs`, `ItemSlot.cs` | The base of a panel of slots, and one slot: for every interface that shows an inventory |
| `UI/Slots/SlotSelection.cs`, `DetailsValue.cs` | The selected slot, and its details |
| `UI/Backpack/BackpackScreen.cs`, `BackpackPanel.cs`, `DropButton.cs` | The backpack screen, the panel of the backpack, and the drop by key and by click |
| `UI/Stations/World/StationMarker.cs`, `UI/Stations/StationWords.cs` | The label above a station, and the words about stations and works |
| `UI/Common/Countdown.cs`, `TimeWords.cs` | How long it is until a tick of the host, and minutes and seconds in words |
| `UI/Common/AbstractOptionsButton.cs` | The base of a button that the options button presses too |
| `UI/Common/AbstractMarker.cs` | The base of a label in the world, which faces the viewer |
| `UI/Options/OptionsScreen.cs`, `OptionWidget.cs`, `OptionWords.cs` | The list of options, one row of it, and the words of an option |
| `UI/Exchange/AbstractExchangeScreen.cs` | What the window of a storage and that of a station have in common |
| `UI/Exchange/ExchangePanel.cs`, `MoveHint.cs` | One side of such a window, and what the buttons would do |
| `UI/Exchange/SlotExchange.cs` | The target whose window is open, and the moves between it and the backpack |
| `UI/Storage/StorageScreen.cs` | The window of a storage |
| `UI/Stations/StationScreen.cs`, `StationPanel.cs`, `StationPreview.cs` | The window of a station, its slots with what each is for, and what the work would make of them |
| `UI/Building/BuildingScreen.cs`, `BuildingDesk.cs` | The building menu, and what its parts share |
| `UI/Building/PiecesPanel.cs`, `PieceWidget.cs`, `PiecePanel.cs`, `BuildButton.cs` | The list of what can be built, one row of it, the selected one, and the button that begins placing it |
| `UI/Building/BuildingWords.cs`, `BuildingAnnouncer.cs` | The words about building, and the messages |
| `UI/Helpers/HelperWords.cs` | The words about helpers and lines |
| `UI/Building/BuildingHint.cs` | The hint of the buttons that belong to building |
| `UI/Letters/LetterBoardScreen.cs`, `LetterDesk.cs` | The letter board, and what its parts share |
| `UI/Letters/LettersPanel.cs`, `LetterWidget.cs`, `LetterPanel.cs` | The list of the letters, one row of it, and the selected letter |
| `UI/Letters/SendButton.cs`, `SendResult.cs` | The button that sends, and what came of it |
| `UI/Slots/WeaponChoicePanel.cs` | The backpack beside the letters and beside the technology tree, where a weapon is picked |
| `UI/Letters/PinnedLetter.cs`, `PinButton.cs`, `PinnedLetterPanel.cs` | The letter a player has pinned, the button for it, and its place on the HUD |
| `UI/Letters/LetterWords.cs`, `LetterAnnouncer.cs` | The words about letters, and the messages about them |
| `UI/Letters/World/MailboxMarker.cs` | The label above the mailbox |
| `UI/Progression/GoldValue.cs`, `ReputationValue.cs` | The two numbers of the treasury |
| `UI/Progression/TechnologyTreeScreen.cs`, `ResearchDesk.cs` | The window of the lectern, and what its parts share |
| `UI/Progression/TreePanel.cs`, `TierWidget.cs`, `ResearchWidget.cs`, `ResearchPanel.cs` | The tree, one tier and one research of it, and the selected one |
| `UI/Progression/ChosenValue.cs`, `ChooseButton.cs` | What the team works for, and the button that changes it |
| `UI/Progression/WorthValue.cs`, `GiveButton.cs`, `GiveResult.cs` | What the selected weapon is worth, the button that gives it, and what came of it |
| `UI/Progression/ResearchWords.cs`, `ResearchAnnouncer.cs` | The words about researches, and the messages about them |
| `UI/Progression/World/LecternMarker.cs` | The label above the lectern |
| `UI/Merchant/MerchantScreen.cs`, `OffersPanel.cs`, `OfferWidget.cs` | The window of the merchant, its offers, and one of them |
| `UI/Merchant/FreeSlotsValue.cs` | How many slots of the backpack are free |
| `UI/Merchant/MerchantWords.cs`, `MerchantAnnouncer.cs` | The words about offers, and the messages about them |
| `UI/Merchant/World/MerchantMarker.cs` | The label above the stall |
| `UI/Slots/ItemWords.cs` | The words about a unit or a stack |
| `UI/Armotheca.UI.asmdef` | The assembly of the module; references Core, Networking, Movement, Interaction, Inventory, Crafting, Processing, Progression, Orders, Building, PurrNet, VContainer, UniTask, TextMeshPro, uGUI and the Input System |
| `Editor/Ui/PlainUiBuilder.cs` | The entry point: which prefabs are written, the two roots, the nesting ([The Prefabs](#the-prefabs)) |
| `Editor/Ui/PlainScreens.cs`, `PlainWidgets.cs` | One method per screen of the menus and per small element that belongs to no feature below |
| `Editor/Ui/PlainSlots.cs`, `PlainLetters.cs`, `PlainBuilding.cs`, `PlainResearch.cs`, `PlainMerchant.cs`, `PlainSaves.cs`, `PlainHud.cs` | The same for everything with slots (the backpack, the windows of targets), for each feature with screens of its own, and for the HUD with the messages |
| `Editor/Ui/UiParts.cs`, `UiLayout.cs` | The elements a screen is made of (fill, text, frame, button, slider, toggle, input field, a row with a label); where they sit: rectangles, rows, columns and grids |
| `Editor/Ui/UiReferences.cs`, `UiPrefabs.cs`, `UiPaths.cs` | Writing references into the components of a prefab; writing, editing and nesting prefabs; where each prefab lies |

---

## Testing Notes

- **PlayMode (`LetterTests`):** the letter board, the messages and the treasury ([_Orders_Module › Testing Notes](../Orders/_Orders_Module.md#testing-notes)).
- **PlayMode (`BuildingScreenTests`),** by key, gamepad and pointer: from the menu to a station that stands, with the price in red and paid; the menu closes with each of its buttons; the D-pad opens it and moves nothing; the hint in every state; a refusal of the host is told.
- **EditMode (`BuildingWordsTests`, `BuildingDeskTests`):** the words of the menu, and the selection that stays.
- **PlayMode (`PinnedLetterTests`):** a letter is pinned by key, by click and with a gamepad, replaced and taken off again; the HUD shows it, follows its pieces, and forgets it when it is paid or missed.
- **EditMode (`MessageFeedTests`):** the order of the messages, how many are kept, and when each goes.
- **EditMode (`LetterWordsTests`):** every criterion, pay and outcome has its words.
- **EditMode (`ContentTests`):** every screen below `PF_UI_Root` and the in-game prefab is in the list of its container, no component of ours in a UI prefab has an empty reference, and `PF_UI_Game` holds nothing of the test tools.
- **PlayMode (`MenuTests`):** from the main menu through the settings, where the volume slider changes the volume at once, to the join screen and back; hosting leads to the lobby, the start into the game with its HUD; the pause button opens the pause screen and the character does not walk behind it; leaving ends in the main menu. A join by address to a port nobody listens on ends offline, with the notice that tells the reason.
- **PlayMode (`LobbySearchTests`):** with a provider that throws, a search ends as failed and a later one that works clears the failure; a search that was replaced changes nothing when it ends late; the join screen shows the failure's text, and the refresh button works again. The tests put the saved settings back as they found them.
- **EditMode (`ItemWordsTests`):** an empty slot has no words; what is no material has a name and a count only; the first line tells how full the stack is; an unknown item goes by its ID; a lump and every condition are told; every clock is told in its own words, and every word has a text.
- **PlayMode (`BackpackScreenTests`):** a host alone, with real key presses. The backpack button opens and closes the screen, and the character stands still behind it; it does nothing while another screen is open; the slots show what the backpack holds and every change at once; the arrow keys go from slot to slot, to the weapon slots and to the buttons, and the last slot keeps its frame, which never shows on the HUD; the details name the selected stack and follow its clock.
- **PlayMode (`BackpackActionTests`):** a tap of the drop button drops one unit and a held one the rest, of the selected stack only and only once; the pointer passing over slots keeps the selection, a click selects and a second one chooses, and `Drop_Button` drops one unit of the slot that was clicked, a weapon too, and is off where there is nothing to drop; the submit button chooses a sword at once, and choosing its slot puts it back; a second weapon of the kind changes places with the first; choosing anything else does nothing.
- **PlayMode (`StorageScreenTests`):** a host alone, by key press and pointer. `F` opens the window and moves nothing; it shows twelve slots at the Raw Shelf and four at the Rack, and closes with its button, the back button and out of reach; `Enter` moves the selected stack and `F` one unit, on either side; a click moves a stack at once and a right click a unit; the hint names the buttons for the keyboard and the gamepad, or the reason; what cannot move is dimmed; with a full backpack only what fits moves; a change from outside shows at once.
- **PlayMode (`ControlsTests`):** the hint, the backpack and the interaction prompt follow a changed button; the drop button can be changed, swapped and reset; with a gamepad that the test adds, a refused button names its reason, once, the row waits on, nothing is saved, and a good button is taken after it.
- **The containers** are tested with the others: [Dependency_Injection › Testing Notes](../Core/Dependency_Injection.md#testing-notes).
- **PlayMode, second process (`TwoPlayerTests`):** the guest's name stands above their character in their colour, and the host's own character shows none.
- **By hand:** gamepad navigation, rebinding with a real device, and how a screen looks.
- **Not tested:** the selection after a click beside every button; the backpack on a client; a real gamepad; a pointer that was really locked when the window of a storage opens.

---

## Waits for Later Steps

What `Scripts/UI` holds on `master` and does not hold here ([Rebuild_Plan](../../Development_Phases/Rebuild_Plan.md#the-order)).

- **The screens, HUD parts and world labels of later systems:** each with its system ([_UI_Flow › Waits](../../GDD/05_UI/_UI_Flow.md#waits-for-later-steps)).
- **A notice with a second button,** for a question with two answers: with the first such question, which is starting the workshop over.
- **Colours by colour vision, click sounds, scrolling a list to its selection:** with the first interface that needs each.
- **The art of the interface** (shapes, sprites, fonts): when the owner of the game ends the white-block phase. The prefabs of `master` were made with art and are not brought back.
