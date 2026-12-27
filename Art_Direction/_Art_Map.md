# Art Map

> Where the look of *Armotheca* is written down. Read [Style](00_Basics/Style.md) first; open the others when the task touches them.
> **Docs hub:** [README](../README.md) · **Game context:** [Vision](../GDD/00_Overview/Vision.md) · **Modeling budgets:** [3D Modeling Guidelines](../Guidelines/Modeling_Guidelines.md)

## Basics

| Doc | Answers | Prompt pieces |
|---|---|---|
| [Style](00_Basics/Style.md) | What is the target look, and how chunky is each kind of asset? | `STYLE`, `STYLE_ENTITY`, `NEGATIVE` |
| [Colour and Light](00_Basics/Colour_and_Light.md) | Which colours, which light, how much glow? | `LIGHT_WORKSHOP`, `LIGHT_REALM`, `GLOW_<ELEMENT>` |
| [Shapes and Materials](00_Basics/Shapes_and_Materials.md) | How thick, how clean, which material, how is a frame built? | `COMPOSITION`, one per material |
| [Characters and Creatures](00_Basics/Characters_and_Creatures.md) | How does everything alive look? | `ARTISAN`, `IMP`, `CREATURE`, `GUARDIAN` |
| [VFX and UI](00_Basics/VFX_and_UI.md) | How does magic move, how does the interface look? | `VFX`, `UI` |
| [Prompting](00_Basics/Prompting.md) | How is a prompt built from the pieces, and how are results recorded? | |
| [References](00_Basics/References/References.md) | What do we take from each reference image? | |

## Shared

What appears in every place.

| Doc | Holds |
|---|---|
| [Player](01_Shared/Player.md) | The artisan: look, palette, model requirements, the `PLAYER` piece, selected pictures |
| [Items](01_Shared/Items.md) | Weapon components |
| [Realm Props](01_Shared/Realm_Props.md) | Exit Portal, Aether Chute, shared rules of resource nodes, marks of earlier smiths |

## Places

Each place has two light colours, one spectacle and one feeling, all in its Scene doc with its `PLACE_`, `LIGHT_` and `SHOT_` pieces.

| Place | Feeling | Docs |
|---|---|---|
| **L00 Workshop** | An ancient forge at the end of the universe | [Scene](02_Locations/L00_Workshop/L00_Scene.md) · [Architecture](02_Locations/L00_Workshop/L00_Architecture.md) · [Plan](02_Locations/L00_Workshop/L00_Plan.md) · [Characters](02_Locations/L00_Workshop/L00_Characters.md) · [Props](02_Locations/L00_Workshop/L00_Props.md) · [Stations](02_Locations/L00_Workshop/L00_Stations.md) |
| **L01 Verdant Corruption** | Beauty that is sick | [Scene](02_Locations/L01_Verdant_Corruption/L01_Scene.md) · [Mobs](02_Locations/L01_Verdant_Corruption/L01_Mobs.md) · [Props](02_Locations/L01_Verdant_Corruption/L01_Props.md) |
| **L02 Pyroclastic Trench** | Walking on something that sleeps | [Scene](02_Locations/L02_Pyroclastic_Trench/L02_Scene.md) · [Mobs](02_Locations/L02_Pyroclastic_Trench/L02_Mobs.md) · [Props](02_Locations/L02_Pyroclastic_Trench/L02_Props.md) |
| **L03 Astral Quarry** | Silence between the stars | [Scene](02_Locations/L03_Astral_Quarry/L03_Scene.md) · [Mobs](02_Locations/L03_Astral_Quarry/L03_Mobs.md) · [Props](02_Locations/L03_Astral_Quarry/L03_Props.md) |
| **L04 Frostbite Cavern** | Holding your breath | [Scene](02_Locations/L04_Frostbite_Cavern/L04_Scene.md) · [Mobs](02_Locations/L04_Frostbite_Cavern/L04_Mobs.md) · [Props](02_Locations/L04_Frostbite_Cavern/L04_Props.md) |
| **Void Room** | A toy factory in the night | [Scene](02_Locations/Void_Room/Void_Room_Scene.md) · [Props](02_Locations/Void_Room/Void_Room_Props.md) |

| Doc | Holds |
|---|---|
| Scene | The place in short, its light, its key shots, selected pictures |
| Mobs, Characters | One section per creature or character: idea, tone, its piece |
| Props | Resource nodes, stations, devices and set dressing |
