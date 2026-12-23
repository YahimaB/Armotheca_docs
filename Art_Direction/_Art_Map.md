# Art Map

> Where the look of *Armotheca* is written down. Read [Style](00_Basics/Style.md) first; open the others when the task touches them.
> **Docs hub:** [README](../README.md) · **Game context:** [Vision](../GDD/00_Overview/Vision.md) · **Modeling budgets:** [3D Modeling Guidelines](../Guidelines/Modeling_Guidelines.md)

## Basics

| Doc | Answers | Prompt pieces |
|---|---|---|
| [Style](00_Basics/Style.md) | What is the target look, and how real is each kind of asset? | `STYLE`, `STYLE_ENTITY`, `NEGATIVE` |
| [Colour and Light](00_Basics/Colour_and_Light.md) | Which colours, which light, how much glow? | `LIGHT_WORKSHOP`, `LIGHT_REALM`, `GLOW_<ELEMENT>` |
| [Shapes and Materials](00_Basics/Shapes_and_Materials.md) | How thick, how worn, which surface, how is a frame built? | `COMPOSITION`, one per material |
| [Characters and Creatures](00_Basics/Characters_and_Creatures.md) | How does everything alive look? | `ARTISAN`, `IMP`, `CREATURE`, `GUARDIAN` |
| [VFX and UI](00_Basics/VFX_and_UI.md) | How does magic move, how does the interface look? | `VFX`, `UI` |
| [Prompting](00_Basics/Prompting.md) | How is a prompt built from the pieces, and how are results recorded? | |
| [References](00_Basics/References/References.md) | What do we take from each reference image? | |

## Places

Each place has two light colours, one spectacle and one feeling.

| Place | Feeling | World colours | Light: main / counter | The one spectacle |
|---|---|---|---|---|
| [L00 Workshop](../Guidelines/Art_Direction/04_Locations/L00_Workshop/L00_Workshop_Prompts.md) | An ancient sanctum at the end of the universe | Blue-grey stone, bronze, lilac glass, oak | Golden light from one side `#FFC98A` / violet shade `#6E6AA8` | The Threshold of Portals: a wall of doors into other worlds |
| [L01 Verdant Corruption](../Guidelines/Art_Direction/04_Locations/L01_Verdant_Corruption/L01_Verdant_Corruption_Prompts.md) | Beauty that is sick | Black-green bark, moss, wet earth | Sickly lime `#A8E04A` / magenta rot `#B23A8E` | The heart tree, open like a wound and glowing inside |
| [L02 Pyroclastic Trench](../Guidelines/Art_Direction/04_Locations/L02_Pyroclastic_Trench/L02_Pyroclastic_Trench_Prompts.md) | Walking on something that sleeps | Basalt, obsidian, ash | Lava orange `#FF6A2B` / smoke blue `#4C5A78` | Falls of lava from a torn sky into the trench |
| [L03 Astral Quarry](../Guidelines/Art_Direction/04_Locations/L03_Astral_Quarry/L03_Astral_Quarry_Prompts.md) | Silence between the stars | Indigo rock, pale dust, old gold | Star violet `#9A6BFF` / lightning yellow `#FFD83D` | A broken moon held together by golden rings |
| [L04 Frostbite Cavern](../Guidelines/Art_Direction/04_Locations/L04_Frostbite_Cavern/L04_Frostbite_Cavern_Prompts.md) | Holding your breath | Deep blue ice, snow, black rock | Glacier cyan `#4FD8F0` / ember `#FFB066` from what people left | A cathedral of ice with something huge frozen in its wall |
| [Void Room](../Guidelines/Art_Direction/04_Locations/Void_Room/Void_Room_Prompts.md) | A toy factory in the night | Slate floor, brass, violet rims | Void violet `#7A5CFF` / lantern amber `#FFB45E` | The room itself: a lit platform hanging in nothing |

**The same craft goes everywhere.** The Exit Portal, the Aether Chute and the marks of earlier smiths are oak, iron and brass in every realm. Players always recognise the way home.

## Not Moved Yet

- The prompts of each place are still in [Guidelines/Art_Direction/04_Locations](../Guidelines/Art_Direction/04_Locations). Their style paragraphs predate the stylised-realism target; use the `STYLE` piece instead.
- The look of each entity is still in its Art doc in `GDD/03_Entities/`.
