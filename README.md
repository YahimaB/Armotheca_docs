# Armotheca Documentation

> **This is the `rebuild` branch.** The systems, entities, screens, balancing sheets and the technical design are emptied here and come back one at a time: [Rebuild_Plan](Development_Phases/Rebuild_Plan.md). The full docs are on `master`. Links to docs that are not back yet lead nowhere on this branch.

**Armotheca** is a co-op game for 1–4 players about a magical weapon workshop and expeditions into other realms. Start with the [Vision](GDD/00_Overview/Vision.md).

## Structure

| Folder | Answers | Organised by |
| --- | --- | --- |
| `GDD/` | What does the player do, and why? | Type of thing. Features are hubs that link the mechanics, entities, locations and UI they use; every thing is described in exactly one place, and tuning values live only in balancing sheets. |
| `Technical_Design/` | How is it built in Unity? | Code module. One module = one `Armotheca.<Module>` namespace = one folder, named like its GDD system. |
| `Guidelines/` | Which standards does every contributor follow? | Discipline |
| `Art_Direction/` | How does it look, and how is a picture of it prompted? | Basics first, then place |
| `Development_Phases/` | When and in what order is it built, and how far is it? | Phase |

```
Armotheca_docs/
├── GDD/
│   ├── 00_Overview/
│   ├── 01_Features/        # F01–F07
│   ├── 02_Systems/         # one folder per system: hub + M_ mechanics
│   ├── 03_Entities/        # Player, Mobs, NPCs, Items, Props: one folder per entity + rosters
│   ├── 04_Locations/       # L00 workshop, L01–L04 realms
│   ├── 05_UI/              # one folder per UI category
│   └── 06_Balancing/       # one sheet per system
├── Technical_Design/
│   ├── Architectures/      # rules across modules
│   └── <Module>/           # one folder per module
├── Guidelines/
├── Art_Direction/
│   ├── 00_Basics/          # the look, prompt pieces, References/
│   ├── 01_Shared/          # player, items, what stands in every realm
│   └── 02_Locations/       # per place: Scene, Mobs or Characters, Props, _Concepts/
└── Development_Phases/
```

## Quick Navigation

**Game design**
- [Vision](GDD/00_Overview/Vision.md): pitch, setting, pillars and locked constraints
- [Core Loop](GDD/00_Overview/Core_Loop.md): how play repeats
- [Glossary](GDD/00_Overview/Glossary.md) and [Changelog](GDD/00_Overview/Changelog.md)
- [Viral Ideas](GDD/00_Overview/Viral_Ideas.md): possible features meant to spread through clips and streams, not yet in the design
- [Operation Pool](GDD/00_Overview/Operation_Pool.md): every operation that could be done to a material; the ones no station does yet are ideas for alternate recipes and later stations
- [Roguelike Breakdown](Roguelike_Breakdown.md): working paper on the roguelike version: how it plays per section, and the decisions of 2026-12-27 that are not in the GDD yet. Its Crafting section and parts of Combat and Factory are superseded by the technology tree
- [Research](GDD/02_Systems/Progression/M_Research.md): the technology tree of eight tiers, with its picture; stations in [_Prop_List](GDD/03_Entities/Props/_Prop_List.md#stations), recipes in [_Item_List](GDD/03_Entities/Items/_Item_List.md#materials), modifiers in [M_Weapon_Modifiers](GDD/02_Systems/Crafting/M_Weapon_Modifiers.md)
- [Inventory](GDD/02_Systems/Inventory/_Inventory_System.md): the base system: what an item is, what a unit of material is, and what an inventory is, from a player's backpack to the floor
- [Processing](GDD/02_Systems/Processing/_Processing_System.md): what a station does with what lies on it
- [Building](GDD/02_Systems/Building/_Building_System.md): how stations and storages come onto the floor, and where they stand
- [Transport](GDD/02_Systems/Transport/_Transport_System.md): the helpers that work a station and carry materials along lines
- [Crafting](GDD/02_Systems/Crafting/_Crafting_System.md): how two components become a weapon, its two stats and its modifiers
- [Orders](GDD/02_Systems/Orders/_Orders_System.md): the letters of the clients, and what they pay
- [_Feature_List](GDD/01_Features/_Feature_List.md): all features with priority and milestone
- [_Module_Map](Technical_Design/_Module_Map.md): all systems with their design and technical docs; each system hub links its balancing sheet
- Entities: [E_Player](GDD/03_Entities/Player/E_Player/E_Player.md) · [_Mob_Roster](GDD/03_Entities/Mobs/_Mob_Roster.md) · [_Client_Roster](GDD/03_Entities/NPCs/Clients/_Client_Roster.md) · [_Item_List](GDD/03_Entities/Items/_Item_List.md) · [_Prop_List](GDD/03_Entities/Props/_Prop_List.md)
- [_World_Map](GDD/04_Locations/_World_Map.md): the workshop and the realms
- [_UI_Flow](GDD/05_UI/_UI_Flow.md): all interfaces and how they connect

**Technical design**
- [Technical Overview](Technical_Design/Technical_Overview.md): tech stack, targets and principles
- [_Architecture_Map](Technical_Design/Architectures/_Architecture_Map.md): which architecture doc answers what
- [Tech_Tree_Data](Technical_Design/Processing/Tech_Tree_Data.md): the one table behind stations, materials, recipes, modifiers and researches
- [Test_Labs](Technical_Design/Automation/Test_Labs.md): scenes with running chains for every tier, and the combat arena

**Guidelines**
- [Assets Structure & Naming](Guidelines/Assets_Naming.md): where files go and what they are called
- [Code Style](Guidelines/Code_Style.md): C# names, member order, when a type is split, and formatting
- [UI Composition](Guidelines/UI_Composition.md): how an interface is put together
- [3D Modeling Guidelines](Guidelines/Modeling_Guidelines.md): what a 3D model must meet

**Art direction**
- [_Art_Map](Art_Direction/_Art_Map.md): which art doc answers what, and the look of each place in one row
- [Style](Art_Direction/00_Basics/Style.md): the target look, soft stylised, and how chunky each kind of asset is
- [Colour and Light](Art_Direction/00_Basics/Colour_and_Light.md) · [Shapes and Materials](Art_Direction/00_Basics/Shapes_and_Materials.md) · [Characters and Creatures](Art_Direction/00_Basics/Characters_and_Creatures.md) · [VFX and UI](Art_Direction/00_Basics/VFX_and_UI.md)
- [Prompting](Art_Direction/00_Basics/Prompting.md): how a prompt is built from the docs' prompt pieces, and how results are recorded
- [References](Art_Direction/00_Basics/References/References.md): what we take from each reference image
- Shared: [Player](Art_Direction/01_Shared/Player.md) · [Items](Art_Direction/01_Shared/Items.md) · [Realm Props](Art_Direction/01_Shared/Realm_Props.md)
- Places: each has a Scene doc with its look, light and key shots, and docs for its mobs or characters and its props; all are listed in [_Art_Map › Places](Art_Direction/_Art_Map.md#places)

**Production**
- [Development Roadmap](Development_Phases/Development_Roadmap.md): the four phases
- [Phase 1 Weekly Plan](Development_Phases/Phase_1_Core_Loop.md): weeks, sources and done criteria
- [Void Factory Prototype](Development_Phases/Prototype_Void_Factory.md): factories in void rooms, tested before they enter the design
- [Build Plan: Factory, Then Combat](Development_Phases/Build_Plan_Factory_And_Combat.md): the order in which the technology tree and the horde come into the build
- [Implementation Status](Development_Phases/Implementation_Status.md): what the build contains and where it differs from these docs

## Writing Documentation

Claude's skills in `.claude/skills/` hold the rules and templates. `docs-routing` decides which type a document belongs to and how files are named; `docs-gdd`, `docs-technical-design`, `docs-guidelines`, `docs-art-direction` and `docs-development-phases` cover one folder each.
