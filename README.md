# Armotheca Documentation

**Armotheca** is a co-op game for 1–4 players about a magical weapon workshop and expeditions into other realms. Start with the [Vision](GDD/00_Overview/Vision.md).

## Structure

| Folder | Answers | Organised by |
| --- | --- | --- |
| `GDD/` | What does the player do, and why? | Type of thing. Features are hubs that link the mechanics, entities, locations and UI they use; every thing is described in exactly one place, and tuning values live only in balancing sheets. |
| `Technical_Design/` | How is it built in Unity? | Code module. One module = one `Armotheca.<Module>` namespace = one folder, named like its GDD system. |
| `Guidelines/` | Which standards does every contributor follow? | Discipline |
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
│   └── Art_Direction/      # + References/, 04_Locations/ (prompts)
└── Development_Phases/
```

## Quick Navigation

**Game design**
- [Vision](GDD/00_Overview/Vision.md): pitch, setting, pillars and locked constraints
- [Core Loop](GDD/00_Overview/Core_Loop.md): how play repeats
- [Glossary](GDD/00_Overview/Glossary.md) and [Changelog](GDD/00_Overview/Changelog.md)
- [Viral Ideas](GDD/00_Overview/Viral_Ideas.md): possible features meant to spread through clips and streams, not yet in the design
- [_Feature_List](GDD/01_Features/_Feature_List.md): all features with priority and milestone
- [_Module_Map](Technical_Design/_Module_Map.md): all systems with their design and technical docs; each system hub links its balancing sheet
- Entities: [E_Player](GDD/03_Entities/Player/E_Player/E_Player.md) · [_Mob_Roster](GDD/03_Entities/Mobs/_Mob_Roster.md) · [_Client_Roster](GDD/03_Entities/NPCs/Clients/_Client_Roster.md) · [_Item_List](GDD/03_Entities/Items/_Item_List.md) · [_Prop_List](GDD/03_Entities/Props/_Prop_List.md)
- [_World_Map](GDD/04_Locations/_World_Map.md): the workshop and the realms
- [_UI_Flow](GDD/05_UI/_UI_Flow.md): all interfaces and how they connect

**Technical design**
- [Technical Overview](Technical_Design/Technical_Overview.md): tech stack, targets and principles
- [_Architecture_Map](Technical_Design/Architectures/_Architecture_Map.md): which architecture doc answers what

**Guidelines**
- [Assets Structure & Naming](Guidelines/Assets_Naming.md): where files go and what they are called
- [Code Style](Guidelines/Code_Style.md): C# names and formatting
- [UI Composition](Guidelines/UI_Composition.md): how an interface is put together
- [3D Modeling Guidelines](Guidelines/Modeling_Guidelines.md): what a 3D model must meet
- [Visual Style](Guidelines/Art_Direction/Visual_Style.md): how everything looks: colour, light, glow, locations, creatures
- [Location prompts](Guidelines/Art_Direction/04_Locations): 3–4 ready prompts per place for an image AI
- [Concept Art Workflow](Guidelines/Art_Direction/Concept_Art_Workflow.md): how concept art is made and recorded

**Production**
- [Development Roadmap](Development_Phases/Development_Roadmap.md): the four phases
- [Phase 1 Weekly Plan](Development_Phases/Phase_1_Core_Loop.md): weeks, sources and done criteria
- [Void Factory Prototype](Development_Phases/Prototype_Void_Factory.md): factories in void rooms, tested before they enter the design
- [Implementation Status](Development_Phases/Implementation_Status.md): what the build contains and where it differs from these docs

## Writing Documentation

Claude's skills in `.claude/skills/` hold the rules and templates. `docs-routing` decides which type a document belongs to and how files are named; `docs-gdd`, `docs-technical-design`, `docs-guidelines` and `docs-development-phases` cover one folder each.
