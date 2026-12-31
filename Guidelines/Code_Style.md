# Code Style

> Who writes C# for *Armotheca* follows this, so that every script reads as if one person wrote it: how things are named, in what order the members of a type stand, when a type is split, what has to stay readable once it is stored, and how code is formatted.
> **Assets:** [Assets Naming](Assets_Naming.md) · **UI elements:** [UI Composition](UI_Composition.md) · **Modules:** [_Module_Map](../Technical_Design/_Module_Map.md)

**Contents:** [1. Names](#1-names) · [2. Member Order](#2-member-order) · [3. Size of a Type](#3-size-of-a-type) · [4. What Is Stored or Sent](#4-what-is-stored-or-sent) · [5. Formatting](#5-formatting)

## 1. Names

`.editorconfig` suggests the casing below in the editor; it does not enforce it.

### Files and Types

- **One public type per file, and the file has its name,** in PascalCase: `ItemStack.cs`.
- **Namespaces** are `Armotheca.<Module>`, the same in every subfolder: `Scripts/Inventory/Domain/` is `Armotheca.Inventory` ([Module Architecture §4](../Technical_Design/Architectures/Module_Architecture.md#4-inside-a-module)).
- **Interfaces** start with `I`: `IInteractable`, `IContinuousInteractable`.
- **Abstract classes** start with `Abstract`: `AbstractMovementState`, `AbstractUiScreen`. No other type has a prefix.
- **Structs** are nouns: `ItemValue`, `ItemStack`.
- **Enums** are singular: `MaterialState`, `ItemCategory`. Only a `[Flags]` enum may be plural: `MaterialConditions`. Values are `PascalCase` and each has an explicit number ([§4](#4-what-is-stored-or-sent)).
- **ScriptableObject classes** end with `Definition`, `Settings`, `Profile`, `Table`, `Recipe` or `Catalog`.
- **UI view components** are named `<Name><ElementType>` ([UI Composition](UI_Composition.md)): `MainMenuScreen`, `NoticePopup`, `LobbyWidget`, `LobbyListPanel`, `PlayerNameMarker`.

### Members

- **Constant and static readonly fields** `PascalCase`: `MaxPerTarget`.
- **Private fields** `_camelCase`, serialized or not: `_firstSelected`.
- **Public fields, properties and methods** `PascalCase`.
- **Parameters, locals and local constants** `camelCase`.
- **Test methods** state the rule they check, with underscores: `Game_code_does_not_search_the_scene`.

### Events and Callbacks

- **Events** start with `On` and say what happened: `OnStateChanged`, `OnSessionEnded`.
- **Event handlers** do not start with `On`, so they are not mistaken for the event: `HandleSessionEnded`, or what they do, `Refresh`. Methods that Unity, PurrNet or a base class calls keep their given names: `OnDestroy`, `OnSpawned`.
- **`Action` fields and parameters** that report something are named like an event: `_onClicked`, `onConfirmed`, not `callback` or `action`. One that carries out work is a verb: `build`, `edit`.

## 2. Member Order

The members of a type stand in this order:

1. **Constants** and `static readonly` data.
2. **Events, then public properties, then public fields.** A static property such as `None` stands with the properties.
3. **Fields that something else fills:** serialized, then injected, then networked state, with an empty line between the three.
4. **Protected and private properties.**
5. **Private `readonly` fields.**
6. **Private fields.**
7. **Constructors.**
8. **Methods,** grouped by what they are for.
9. **Equality** (`Equals`, `GetHashCode`, operators).

```csharp
public class Example                                     // a sketch: no real type has all nine
{
    private const int MaxPerTarget = 2;                  // 1 constants and static readonly

    public event Action OnOpened;                        // 2 events, public properties, public fields
    public bool IsOpen => _isOpen.value;

    [SerializeField] private Transform _hinge;           // 3 filled by something else: serialized,

    [Inject] private IHostClock _clock;                  //   injected,

    private readonly SyncVar<bool> _isOpen = new();      //   networked, an empty line between the three

    private bool IsMoving => _openedAt != 0;             // 4 protected and private properties

    private readonly List<ulong> _players = new();       // 5 private readonly fields

    private uint _openedAt;                              // 6 private fields

    public Example(Transform hinge) { ... }              // 7 constructors

    public static Example Of(Transform hinge) { ... }    // 8 methods: those that make a value,

    private void OnEnable() { ... }                      //   lifecycle and entry points as they run,

    // ---------- Opening ----------

    public void Open() { ... }                           //   then a group per job,
    private void Turn() { ... }                          //   each helper below its caller

    public bool Equals(Example other) { ... }            // 9 equality
}
```

Where the list leaves a choice:

- **A member that fits two steps stands at the first of them:** a networked field is `readonly` and still stands in step 3, a `static readonly` field in step 1.
- **`internal` counts as public.**
- **A nested type is the last thing in its type,** after equality.
- **Inside step 8:** static methods that make a value come first, then lifecycle methods and entry points in the order they run, then one group per job. A private helper stands below its caller, or at the end of its group when several methods of the group call it; one that several groups call goes into a last group of its own.
- **Each group of methods gets a section comment** (`// ---------- Clock ----------`) once a type has more than one. A group of one or two methods can go without.
- **In a test class** the tests are grouped by the rule they check, in the order the rules stand in the type under test. Their helpers follow step 8.

## 3. Size of a Type

- **A type with a second job is split,** and so is one past about 250 lines: `MaterialRules` says what a material is, `ClockRules` what its clock does. Where the parts of a component go: [Gameplay Architecture §1](../Technical_Design/Architectures/Gameplay_Architecture.md#1-the-mechanic-slice) and [§3](../Technical_Design/Architectures/Gameplay_Architecture.md#3-entity-composition).
- **Values that travel together through several methods become a small struct** (`InteractionPrompt`), not a row of `out` parameters.
- **Do not extract for its own sake:** no type for three lines with one caller, and no interface with a single implementer, unless it is a port between modules ([Module Architecture §5](../Technical_Design/Architectures/Module_Architecture.md#5-ports)) or a test replaces it.

## 4. What Is Stored or Sent

What a prefab, a scene, an asset or a saved file stores must still be read after the code changes:

- **Renaming a serialized field** also renames its key in everything that stores it: prefabs, scenes, data assets, saved settings. Both change in one commit, or the stored values are lost. `[FormerlySerializedAs]` is never used: the old name would stay in the code for good.
- **Every value of an enum has an explicit number:** `Solid = 0`, `Flame = 1`. A number that an asset or a saved file holds is never changed and never given to another value; a new value takes a new number, wherever it stands in the list.
- **The fields of a type that is sent over the network may change their order** while the game is in development: every peer of a session runs the same build.

## 5. Formatting

- **The rules are in `Armotheca_unity/.editorconfig`.** Editors that read it apply them, and they win over personal settings. What shows most: braces are never left out, every method has a `{ }` body and `=>` is for properties, every local variable is a `var`, and nothing is written with `this.`.
- **It does not sort members:** [§2](#2-member-order) is yours to get right.
- **Before a commit, format the files you changed:** `jb cleanupcode` with the profile **Built-in: Reformat & Apply Syntax Style** (the full command is in `Armotheca_unity/CLAUDE.md`), or in Rider **Code › Reformat and Cleanup** with the same profile.
- **Comments say why, not what.**
- **Third-party code** (`Assets/ThirdParty`, packages) is not reformatted: it is never edited ([Assets Naming §3](Assets_Naming.md#folder-rules)).
