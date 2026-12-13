# Code Style

> Who writes C# for *Armotheca* follows this, so that every script reads as if one person wrote it.
> **Assets:** [Assets Naming](Assets_Naming.md) · **UI elements:** [UI Composition](UI_Composition.md) · **Modules:** [_Module_Map](../Technical_Design/_Module_Map.md)

## 1. Names

- **File name = class name**, PascalCase, one public type per file: `AssemblyBench.cs`.
- **Interfaces** start with `I`: `IDamageable`, `IContinuousInteractable`.
- **Abstract classes** start with `Abstract`: `AbstractMovementState`, `AbstractUiScreen`. Other classes have no prefix.
- **Structs** are nouns without a prefix: `ItemValue`, `DamageInfo`.
- **Enums** are singular, without an `E` prefix: `DoorState`, `WeaponType`. Only a `[Flags]` enum may be plural. Values are `PascalCase`.
- **ScriptableObject classes** end with `Definition`, `Settings`, `Profile`, `Table`, `Recipe` or `Catalog`.
- **Namespaces** follow `Armotheca.<Area>` and match the `Scripts/` folder ([Assets Naming §3](Assets_Naming.md#3-assets-folder-structure)).
- **UI view components** are named `<Name><ElementType>` ([UI Composition](UI_Composition.md)): `MainMenuScreen`, `ConfirmPopup`, `LetterWidget`, `LetterQueuePanel`, `LetterBoardWorldUI`.
- **Private fields** `_camelCase`, in the Inspector or not: `_outputSocket`. **Constants and static readonly fields** `PascalCase`: `MaxVoices`.
- **Properties and methods** `PascalCase`; **parameters and locals** `camelCase`.
- **Events** start with `On` and say what happened: `OnStateChanged`, `OnLetterExpired`.
- **`Action` fields and parameters** that report something are named like an event: `_onClicked`, `onConfirmed`, not `callback` or `action`. One that carries out work is a verb: `build`, `edit`.
- **Methods that handle an event** do not start with `On`, so they are not mistaken for it: `HandleLetterExpired`, or what they do, `Refresh`. Methods that Unity, PurrNet or a base class calls keep their given names: `OnDestroy`, `OnSpawned`.
- **Renaming an Inspector field** also renames the key in every prefab, scene and data asset that stores it. Rename both in one change or keep the old name with `[FormerlySerializedAs]`, or the stored values are lost.

## 2. Formatting

The rules are in `Armotheca_unity/.editorconfig`, taken from the `ssb-client` project. Rider and VS Code apply them by themselves, and they win over personal settings. Before a commit, run **Code › Reformat and Cleanup** in Rider with the profile **Built-in: Reformat & Apply Syntax Style**.

Use `var` for local variables. `.editorconfig` asks for it only where the type is apparent.

Third-party code (`Assets/ThirdParty`, packages) is not reformatted.
