# Assets Structure & Naming

> Who adds a file to the Unity project or to `Sources/` follows this: where the file goes and what it is called.
> **Modeling:** [3D Modeling Guidelines](Modeling_Guidelines.md) · **UI:** [UI Composition](UI_Composition.md) · **Code:** [Code Style](Code_Style.md)

**Contents:** [1. General Rules](#1-general-rules) · [2. Zones](#2-zones) · [3. Assets Folder Structure](#3-assets-folder-structure) · [4. Asset Prefixes](#4-asset-prefixes) · [5. Data Assets (ScriptableObjects)](#5-data-assets-scriptableobjects)

---

## 1. General Rules

1. **PascalCase words, underscores between parts.** Each part of a name is written in PascalCase (`AssemblyBench`, `StarMetal`); underscores only separate the parts.
2. **Name pattern:** `Prefix_Zone_AssetName_Variant_Suffix` — use only the parts that apply.
3. **English only, no spaces**, no special characters except `_`.
4. **No version tags** (`_final`, `_new`, `_v2`, `_old`). Git keeps the history.
5. **Variants are two-digit numbers:** `SM_Shop_Barrel_01`, `SM_Shop_Barrel_02`.
6. **Full words, no private abbreviations.** Only the prefixes and suffixes listed in this document are abbreviated.
7. **File name = asset identity.** Do not rename an asset without updating references (Unity keeps GUIDs, but docs, data IDs and search habits break).

---

## 2. Zones

The same zones are used in folders and in asset names.

| Zone token | Meaning | Docs counterpart |
|---|---|---|
| `Common` | Used everywhere (workshop and realms) | `GDD/02_Systems` (Movement, Interaction, Combat) |
| `Shop` | The workshop pocket realm | `GDD/04_Locations/L00_Workshop` |
| `Realm` | Shared by all realms (Exit Portal, Aether Chute, shared rocks) | `GDD/04_Locations/_World_Map` |
| `Verdant` | Verdant Corruption | `GDD/04_Locations/L01_Verdant_Corruption` |
| `Pyro` | Pyroclastic Trench | `GDD/04_Locations/L02_Pyroclastic_Trench` |
| `Astral` | Astral Quarry | `GDD/04_Locations/L03_Astral_Quarry` |
| `Frost` | Frostbite Cavern | `GDD/04_Locations/L04_Frostbite_Cavern` |
| `Character` | Player characters | `GDD/03_Entities/Player` |
| `Mob` | Creatures (used together with the realm in folders) | `GDD/03_Entities/Mobs` |
| `Weapon` | Weapon components | `GDD/03_Entities/Items/Components` |
| `UI` | Interface assets | `GDD/05_UI` |

- Exploration content lives under `Realms/` in `Art`, `Prefabs`, `Audio` and `Scenes`.
- Short realm tokens (`Pyro`) are used in **file and folder names**. Full realm names (`PyroclasticTrench`) are used only for **data assets and IDs that represent the realm itself** (`Realm_PyroclasticTrench`, `Door_PyroclasticTrench`) and for realm scenes.

---

## 3. Assets Folder Structure

```
Assets/
├── _Project/                           # everything we make (underscore keeps it on top)
│   ├── Art/
│   │   ├── Characters/<Name>/
│   │   ├── Weapons/<Kind>/<Material>/          # Blade/StarMetal, Core/Frost, LongShaft/BogOak
│   │   ├── Common/
│   │   │   ├── Props/<Name>/
│   │   │   └── TrimSheets/
│   │   ├── Shop/
│   │   │   ├── Architecture/
│   │   │   ├── Props/<Name>/
│   │   │   └── Workstations/<Name>/
│   │   ├── Realms/
│   │   │   ├── Shared/                         # Exit Portal, Aether Chute, shared rocks
│   │   │   └── <Realm>/                        # Verdant, Pyro, Astral, Frost
│   │   │       ├── Environment/
│   │   │       ├── Nodes/<Name>/
│   │   │       └── Mobs/<Name>/
│   │   ├── Animations/                         # shared Humanoid clips
│   │   ├── VFX/                                # Elements, Portals, QualityGlow, Hits
│   │   ├── Shaders/
│   │   └── UI/
│   │       ├── Sprites/  Icons/  Fonts/
│   ├── Audio/
│   │   ├── Music/  Ambience/
│   │   └── SFX/<Zone>/
│   ├── Data/                                   # ScriptableObject instances (design data)
│   │   ├── Inventory/                          # Inventory_, Filter_
│   │   ├── Items/                              # Item_
│   │   ├── Crafting/                           # Stock_, Modifier_, WeaponType_
│   │   ├── Processing/                         # Station_, Recipe_, Step_
│   │   ├── Automation/                         # Link_, Store_
│   │   ├── Orders/                             # Archetype_
│   │   ├── Progression/                        # Research_
│   │   ├── Realms/                             # Realm_, Door_, NodeTable_, MobTable_, Grid_
│   │   ├── Nodes/                              # Node_
│   │   ├── Mobs/                               # Mob_, AttackPattern_
│   │   ├── Guardians/                          # Guardian_, GuardianAttack_
│   │   ├── Endgame/                            # Ritual_, Step_Ritual_
│   │   ├── Market/                             # Goods_
│   │   ├── Combat/                             # AttackProfile_, AttackModifier_
│   │   ├── Labs/                               # what only a lab uses, such as the arena's Realm_ and Door_ (generated)
│   │   └── Settings/                           # Settings_
│   ├── Prefabs/
│   │   ├── Common/  Shop/  Stations/  Characters/  Weapons/
│   │   ├── Realms/Shared/  Realms/<Realm>/
│   │   ├── UI/                                 # one folder per UI feature (UI Composition §2)
│   │   └── Network/                            # NetworkManager, bootstrap
│   ├── Scenes/
│   │   ├── Boot.unity  MainMenu.unity  Workshop.unity
│   │   ├── Realms/                             # Realm_VerdantCorruption.unity, ...
│   │   ├── Labs/                               # Lab_Tier_1.unity to Lab_Tier_8.unity, Lab_Arena.unity (generated)
│   │   └── Sandbox/<PersonName>/               # personal test scenes, never referenced by the game
│   ├── Scripts/                                # one folder + .asmdef per module of _Module_Map
│   │   ├── <Module>/
│   │   └── Editor/  DevTools/
│   ├── Settings/                               # URP assets, Input Actions, Volume profiles, Physics
│   └── Tests/
│       ├── EditMode/  PlayMode/
├── PurrNet/                            # files PurrNet generates (RPC reflection cache), do not edit; the package itself is installed via the Package Manager
├── Plugins/                            # Steamworks.NET (if not installed as a package), native plugins
└── ThirdParty/                         # Asset Store packs, never edited in place
```

### Folder rules
- Folder names are PascalCase. **Category folders are plural** (`Props`, `Mobs`, `Workstations`); **a folder for one asset is singular** and named after it (`AssemblyBench`, `BrambleStalker`).
- **One folder per asset** in `Art/`: mesh, textures and materials of the asset live together. Add `Textures/` and `Materials/` subfolders only when an asset has more than ~10 files.
- **Generated greybox content is changed in code.** **Armotheca › Generate › Rebuild Greybox** writes data assets, prefabs and scenes from `Scripts/Editor/Greybox` and overwrites edits to them.
- **Third-party content is never edited.** To modify an Asset Store asset, copy it into `_Project/` and rename it to our conventions.
- **Source files stay outside `Assets/`** (`.blend`, `.spp`, `.psd`, `.kra`, audio projects), in `Sources/` (see below). Only exported FBX, PNG/TGA and WAV/OGG files enter `Assets/`.
- **Script folders match namespaces** from the [Module Map](../Technical_Design/_Module_Map.md). Each has an assembly definition named after the namespace: `Scripts/Combat/Armotheca.Combat.asmdef`. Inside, modules use `Data/`, `Domain/`, `Runtime/` and `View/`; `Scripts/UI/` is sorted by feature ([UI Composition §2](UI_Composition.md#2-categories)).
- **Git:** commit `.meta` files; binaries (fbx, png, tga, psd, wav, ogg) go through Git LFS.

### Sources folder

Art source files live in `Sources/` at the root of the Armotheca repository: one folder per kind of source, then one per GDD thing that has art, named by its GDD ID.

```
Sources/
├── Models/  Sprites/  Audio/  VFX/
│   └── <ID>/                   # E_<Name>, L<NN>_<Name>, UI_<Name>, M_<Name>
├── Materials/                  # procedural materials shared by several models: <Category>/<Name>/
├── Generation/                 # working files of pictures and other assets being generated; empty between runs
└── _Shared/                    # project-wide work: music, ambience, mixer, shared VFX
```

Each `<ID>` folder uses the parts of this layout it needs:

```
<ID>/
├── Requirements.json           # what this resource must be, taken from the docs by the skill mediator-docs-to-source, not by hand
├── _References/                # files made outside the project
├── Art/                        # generated working images
│   ├── _Character_Sheet/       # full-figure reference sheets
│   └── <PartName>_Sheet/       # reference sheets of one part (Hood_Sheet)
├── External/                   # inputs and outputs of external services, one folder each (Tripo, Mixamo, Moddif);
│                               # downloads from asset sites (PolyHaven, AmbientCG), each with a Source.json
├── Blender/                    # Blender working scenes and the helper scripts run inside them
├── Results/                    # final exports ready for Unity, the separate channel maps packed into _MAS,
│                               # and the manifests describing them (Animation_Manifest.json, Audio_Manifest.json,
│                               # UI_Manifest.json, Level_Manifest.json)
└── Review/                     # captures and evidence records: OFF/ON comparisons, listening captures, verdicts
```

Each last-level folder in `Art/` may hold a `prompts.json` that logs its generation requests ([Prompting §2](../Art_Direction/00_Basics/Prompting.md#2-recording-results)). Concept and reference pictures for the art docs are not kept in `Sources/`: they are generated in `Generation/<ID>_<NN>_<Name>/`, the approved one moves into the `_Concepts/` folder beside its art doc in `Art_Direction/`, and the working folder is deleted.

---

## 4. Asset Prefixes

| Asset type | Prefix | Pattern | Example |
|---|---|---|---|
| Static mesh (FBX) | `SM_` | `SM_<Zone>_<Name>` | `SM_Shop_AssemblyBench` |
| Skeletal mesh (FBX) | `SK_` | `SK_<Zone>_<Name>` | `SK_Mob_BrambleStalker` |
| Weapon component mesh | `SM_` | `SM_Weapon_<Kind>_<Material>` | `SM_Weapon_Blade_StarMetal` |
| Texture | `T_` | `T_<AssetName>_<MapSuffix>` | `T_Shop_AssemblyBench_BC` |
| Trim sheet / tileable texture | `T_Trim_` / `T_Tile_` | `T_Trim_<Material>_<MapSuffix>` | `T_Trim_WoodPlanks_N` |
| Material | `M_` | `M_<AssetName>` | `M_Shop_AssemblyBench` |
| Shader Graph / Sub Graph | `SG_` / `SSG_` | `SG_<Name>` | `SG_PortalSurface`, `SSG_RuneGlow` |
| Prefab | `PF_` | `PF_<Zone>_<Name>` | `PF_Shop_AssemblyBench` |
| Station of the technology tree | `PF_` | `PF_Station_<StationId>` | `PF_Station_CinderKiln` |
| Prefab variant | `PF_` | `PF_<Zone>_<Base>_<Variant>` | `PF_Mob_BrambleStalker_Elite` |
| Animation clip | `A_` | `A_<Rig>_<Action>` | `A_Player_Roll`, `A_BrambleStalker_Lunge` |
| Animator Controller | `AC_` | `AC_<Rig>` | `AC_Player` |
| Animator Override Controller | `AOC_` | `AOC_<Rig>_<Variant>` | `AOC_Player_Staff` |
| Avatar Mask | `AM_` | `AM_<Rig>_<Part>` | `AM_Player_UpperBody` |
| VFX (particle prefab / VFX Graph) | `VFX_` | `VFX_<Category>_<Name>` | `VFX_Element_Fire_Orb`, `VFX_Portal_Swirl` |
| Sound effect | `SFX_` | `SFX_<Zone>_<Source>_<Action>_<Variant>` | `SFX_Shop_Anvil_Strike_01` |
| Music / Ambience | `MUS_` / `AMB_` | `MUS_<Context>` | `MUS_Workshop_Day`, `AMB_Frost_Cave` |
| Audio Mixer | `MIX_` | `MIX_<Name>` | `MIX_Master` |
| UI prefab | `PF_UI_` | `PF_UI_<Name>_<ElementType>` (element types: [UI Composition §3–6](UI_Composition.md#3-structural-elements)) | `PF_UI_Letter_Widget` |
| UI sprite | `UI_` | `UI_<ElementType>_<Name>`, so sprites of one kind sort together | `UI_Icon_Element_Frost` |
| Font asset (TextMeshPro) | `FNT_` | `FNT_<Family>_<Weight>` | `FNT_Parchment_Bold` |
| Physics material | `PM_` | `PM_<Surface>` | `PM_Ice` |
| Render texture | `RT_` | `RT_<Purpose>` | `RT_CharacterPreview` |
| Input Actions | `IA_` | `IA_<Context>` | `IA_Player`, `IA_UI` |
| Volume profile (post-processing) | `VP_` | `VP_<Context>` | `VP_Workshop`, `VP_Realm_Pyro` |
| Timeline | `TL_` | `TL_<Event>` | `TL_UberWeaponVictory` |
| Lighting settings | `LS_` | `LS_<Scene>` | `LS_Workshop` |
| Scene | *(none)* | `<Name>` / `Realm_<FullRealmName>` | `Workshop`, `Realm_VerdantCorruption` |

### Texture map suffixes

| Suffix | Map |
|---|---|
| `_BC` | Base Color (+ alpha if needed) |
| `_N` | Normal |
| `_MAS` | Metallic + Ambient Occlusion + Smoothness, packed in one texture |
| `_E` | Emission |
| `_9S` | UI sprite set up for 9-slicing (appended after the name: `UI_Frame_Parchment_9S`) |

The separate channel maps packed into `_MAS` stay in `Sources/` and never enter `Assets/`. They use the full map name: `_Metallic`, `_AO`, and `_Smoothness` or `_Roughness` as the tool produced it (`T_Shop_AssemblyBench_Roughness`).

### Names inside models (FBX hierarchy)

| Object | Pattern | Example |
|---|---|---|
| LOD meshes | `<MeshName>_LOD0..2` | `SM_Shop_Anvil_LOD1` |
| Attachment points | `Socket_<Purpose>` | `Socket_Payload`, `Socket_Input`, `Socket_Output` |
| Interaction point | `Interact_Point` | — |
| Collision meshes | `COL_<Name>` | `COL_AnvilBase` |
| Animated moving parts | `Part_<Name>` | `Part_Bellows`, `Part_LatheChuck` |

---

## 5. Data Assets (ScriptableObjects)

Data asset names start with the short type name, followed by the identity. The identity part is also the asset's ID in code (`DoorId`, `MobId`, …).

| ScriptableObject type | Prefix | Example |
|---|---|---|
| `StockDefinition` | `Stock_` | `Stock_StarSteel` |
| `ModifierDefinition` / `AttackModifierDefinition` | `Modifier_` / `AttackModifier_` | `Modifier_Forked` |
| `WeaponTypeDefinition` | `WeaponType_` | `WeaponType_Sword` |
| `ItemDefinition` | `Item_` | `Item_IronOre` |
| `InventoryDefinition` | `Inventory_` | `Inventory_Player_Backpack`, `Inventory_Store_Rack` |
| `ItemFilterDefinition` | `Filter_` | `Filter_WandOrStaff` |
| `StationDefinition` | `Station_` | `Station_RuneAnvil` |
| `ProcessingRecipe` | `Recipe_<Station>_`, `Recipe_Fit_` | `Recipe_RuneAnvil_Blade`, `Recipe_FrostStand_FreezeLiquid`, `Recipe_Fit_Forked` |
| Settings of one process step | `Step_<Station>_` | `Step_RuneAnvil_Strike` |
| `StoreDefinition` / `LinkDefinition` | `Store_` / `Link_` | `Store_Rack`, `Link_Pipe` |
| `ResearchDefinition` | `Research_` | `Research_SpiritStand` |
| `ClientArchetypeDefinition` | `Archetype_` | `Archetype_ArcaneAcademy` |
| `DoorDefinition` | `Door_` | `Door_PyroclasticTrench` |
| `RealmDefinition` | `Realm_` | `Realm_PyroclasticTrench` |
| `NodeSpawnTable` / `MobSpawnTable` / `RealmGrid` | `NodeTable_` / `MobTable_` / `Grid_` | `NodeTable_PyroclasticTrench` |
| `ResourceNodeDefinition` | `Node_` | `Node_IronVein` |
| `MobDefinition` | `Mob_` | `Mob_BrambleStalker` |
| `AttackPatternDefinition` | `AttackPattern_` | `AttackPattern_Lunge` |
| `GuardianDefinition` / `GuardianAttackDefinition` | `Guardian_` / `GuardianAttack_` | `Guardian_VerdantElder` |
| `RitualDefinition` | `Ritual_` | `Ritual_PrimordialArmament` |
| `SwordSwingProfile` / `MagicOrbProfile` | `AttackProfile_` | `AttackProfile_SwordSwing` |
| `MovementSettings`, `OrderSettings` and other settings | `Settings_` | `Settings_Movement` |
| Catalogs: the list of all assets of one kind | `Catalog_` | `Catalog_Items` |

What a component is made from is a `Stock_`, never a `Material_`, so crafting materials are not confused with Unity rendering materials (`M_`).

