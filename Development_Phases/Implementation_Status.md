# Implementation Status

> Part of the [Development Roadmap](Development_Roadmap.md) · Values: [Balancing](../GDD/06_Balancing/Combat.md) · Modules: [_Module_Map](../Technical_Design/_Module_Map.md)

**State of:** 2026-12-13, `master`: version 0.04.00 plus the six dependency-injection containers, the UI without presenters and the split gameplay classes (structure only, no change in play intended). The whole campaign can be played in white blocks, from the first letter to the Uber-Weapon and Prestige. No final art, no Steam, no playtests yet. The branch `prototype/void-factory` adds the [Void Factory](Prototype_Void_Factory.md) and the [Void Merchant](../GDD/02_Systems/Progression/M_Void_Merchant.md); both are on `master` since; this document covers them only where a row below names them. **The design of 2026-12-26 to 2026-12-28 is being built** after the [Build Plan](Build_Plan_Factory_And_Combat.md). Done: the whole factory part, F1 to F8, and the whole combat part, C1 to C6: two weapon slots that attack by themselves in realms with sword, wand and staff, all 24 modifiers, the hit rules with armour, size and critical hits, and the horde: mites, shellbacks and spitters in their skins, stalkers and slimes, in waves in all four realms. In a combat arena every modifier can be tried on every enemy. Realms are seen from high above, doors show a forecast that turns and is saved, treatments wear off, and rigs planted on nodes send raws to the basket of the door until the horde breaks them. The tree is there as data, and all 42 stations are prefabs with their models, recipes, fires and leftovers; the five of Tier I stand in the hall and make a sword by hand. Vessels, clocks and stores work, and all 24 modifiers can be made and worked in. Stations and stores are built, moved and taken down on the hall's floor and in four void rooms, and every floor is saved. Imps, Bound Tools, links and the rules for neighbours work: a void room makes Cast Steel and Blasting Powder without a player. The technology tree is researched with pattern weapons at the Armoury and opens stations, recipes, doors, rooms and arenas. In eight labs every station of its tier stands in running chains.

**Contents:** [Versions](#versions) · [Where the Build Differs From the Docs](#where-the-build-differs-from-the-docs) · [Architecture Not Followed Yet](#architecture-not-followed-yet) · [How the Reference Classes Are Split](#how-the-reference-classes-are-split) · [Assets That Don't Follow the Naming Rules](#assets-that-dont-follow-the-naming-rules) · [Not Built](#not-built) · [Verified](#verified)

## Versions

Each version is a git tag.

| Version | Content |
| --- | --- |
| 0.00.01 | Main menu, settings, lobby, two portal worlds, gathering, crafting |
| 0.01.00 | Combat, magic, mobs, core crafting, letters and gold |
| 0.02.00 | Realm pressure, drop-chute, five clients, co-op hardening |
| 0.03.00 | Four realms, Apex Guardians, workshop tiers, door purchases, saving |
| 0.04.00 | Ritual, victory, Prestige, sound, particles, remapping, colour options |

## Where the Build Differs From the Docs

| Topic | Docs | Build | Why |
| --- | --- | --- | --- |
| Sessions | Steam lobby and transport | LAN search and direct address over UDP, behind the same `ILobbyProvider` | Needs a Steam app and SDK |
| Rune Lift | The only way up the tower ([L00_Workshop](../GDD/04_Locations/L00_Workshop/L00_Workshop.md#layout)) | Not built: a violet mark on the tower's floor; the upper walkways are scenery | No mechanic doc yet ([_Prop_List › Gaps](../GDD/03_Entities/Props/_Prop_List.md#gaps)) |
| Doors in the tower | Eight per level | Eight slots round the ground level; a door with its hatch only for each void room that exists, so four | Four void rooms are defined; the upper levels wait for the Rune Lift |
| The hall's look | Stations stand where the team builds them | The art scene still holds the stations and shelves of the old design; the generated scene stops drawing them, but their lights stay on | The art scene is not generated |
| Crucible Hall's horn | The tip floats apart and drifts back at Tier 3 ([L00_Workshop › Layout](../GDD/04_Locations/L00_Workshop/L00_Workshop.md#layout)) | The horn is whole; a research gate stands at the break | Needs a reconstruction moment that is not designed yet |
| Player leaves during the ritual | Open question | The phase goes on with whoever is left | Player count is read at every phase start and strike |
| Wielding the Uber-Weapon | Open question | No; it floats above the crucible | Left for design |
| Emergency Tokens | Spent on instant workshop buffs ([M_Currencies](../GDD/02_Systems/Progression/M_Currencies.md)) | Counted and saved, no use yet | The docs don't say which buffs |
| Letter Commission Board | A World Space interface on the 3D board ([UI_Letter_Commission_Board](../GDD/05_UI/World/UI_Letter_Commission_Board.md)) | A full screen, `PF_UI_LetterBoard_Screen` | Not recorded |
| Letter board keys | Space or A pins, E or X dispatches ([UI_Letter_Commission_Board](../GDD/05_UI/World/UI_Letter_Commission_Board.md)) | On-screen buttons only | Not recorded |
| Letter dossier | Shows the penalty, the number behind the quality tier and the Flawless bonus | None of the three | Not recorded |
| Rejection messages | Name the required and the delivered quality ([UI_Letter_Commission_Board](../GDD/05_UI/World/UI_Letter_Commission_Board.md)) | Short general messages | Not recorded |
| Letter alert | A sound and a screen effect for SOS letters that run out ([UI_Letter_Commission_Board](../GDD/05_UI/World/UI_Letter_Commission_Board.md)) | The timer of every letter turns red | Not recorded |
| Flux | A chance-based extra of ore veins ([M_Harvesting](../GDD/02_Systems/Exploration/M_Harvesting.md)) | No such item | Not recorded |
| Items | Kinds material, component, weapon, helper, letter and catalyst; material state, shape and container read from a unit; four conditions ([Items](../Technical_Design/Inventory/Items.md)) | Built on 2026-12-30: the new kinds as an enum and a field of the definition, `MaterialState`, `MaterialShape`, `MaterialContainer`, `ClockKind`. Units of helpers and catalysts are still made as materials, and the fourteen conditions stand | Tests written, not run; the cut to four conditions is assessed, not started |
| Where items are held | One inventory component with a slot count and an item filter for every place, one service that moves a unit ([_Inventory_Module](../Technical_Design/Inventory/_Inventory_Module.md)) | A class for each kind of place: `ItemSocket`, `ItemTray`, `MaterialStore`, `PlayerBackpack`, and more in Processing and Automation; no `Armotheca.Inventory` assembly | Designed on 2026-12-29, not built ([build plan](Build_Plan_Factory_And_Combat.md#left-for-later)) |
| The interact button | Three inputs at every target: a press moves one unit, a hold does the target's job, the options button does the rest ([M_Targeting](../GDD/02_Systems/Interaction/M_Targeting.md#the-three-inputs)) | Press and hold only; what they do depends on what the hands hold | Designed on 2026-12-29, not built ([build plan](Build_Plan_Factory_And_Combat.md#left-for-later)) |
| What a player carries | Two weapon slots and a backpack; whatever a player takes goes into the backpack, and nothing is carried in the hands ([M_Inventory_Player](../GDD/02_Systems/Inventory/M_Inventory_Player.md)) | Hands that hold one item, beside the weapon slots and a backpack for solids; keys `1`–`2` draw a weapon, `G` drops, carrying slows a player and blocks roll, and stations, the bench and the mail tube take what the hands hold | Designed on 2026-12-29, not built ([build plan](Build_Plan_Factory_And_Combat.md#left-for-later)) |
| The Armoury's weapons | One mesh per weapon with vertex colours, one material ([The Armoury](../Technical_Design/Progression/_Progression_Module.md#the-armoury)) | Every weapon keeps its blocks, without shadows and particles; a full wall is several hundred renderers | Needs a shader that reads vertex colours |
| Carrying | Pixies send wisps and nixies a stream along lines, molten metal included; stations have input slots and perches ([M_Material_Transport](../GDD/02_Systems/Processing/M_Material_Transport.md)) | Imps walk routes, a Channel pours molten metal next door, Pipes with the film rule and Hoppers are links, a station has no input buffer, and the Smoke Snare, Bound Smoke, Smoke Ink and Smoke Rune still carry "Wisp" in their names | Designed on 2026-12-29, not built ([build plan](Build_Plan_Factory_And_Combat.md#left-for-later)) |
| Essences | Mobs drop essence cores, the Essence Extractor of Tier II draws their essence out, and every recipe takes the essence; the Tier IV liquid is Essence Concentrate ([_Item_List](../GDD/03_Entities/Items/_Item_List.md#raw-materials)) | 31 stations and no Essence Extractor; the drops are Verdant Essence, Salamander Ichor, Wraith Essence and Void Slime Core and go into recipes whole; the liquid is called Essence | Designed on 2026-12-29, not built ([build plan](Build_Plan_Factory_And_Combat.md#left-for-later)) |
| Station helpers | Imps of three tiers work a station; a higher tier works faster ([M_Material_Processing](../GDD/02_Systems/Processing/M_Material_Processing.md#hands-and-helpers)) | The Bound Tool, at one pace; "imp" is still the walking carrier | Designed on 2026-12-29, not built ([build plan](Build_Plan_Factory_And_Combat.md#left-for-later)) |
| Conditions | Four: Hot, Cold, Charged and Sealed; nothing spoils a neighbour ([M_Item_Conditions](../GDD/02_Systems/Inventory/M_Item_Conditions.md#material-conditions)) | Fourteen conditions; something Tainted spoils something Pure beside it, and the Sky Stand cleans by moonlight | Designed on 2026-12-29, not built ([build plan](Build_Plan_Factory_And_Combat.md#left-for-later)) |
| Smoke nobody catches | A wisp rises ([_Automation_Module › Neighbours](../Technical_Design/Automation/_Automation_Module.md#neighbours)) | It is gone without a picture | Not built yet |
| Controls | No attack button and no weapon keys ([M_Auto_Attack](../GDD/02_Systems/Combat/M_Auto_Attack.md), [M_Inventory_Player](../GDD/02_Systems/Inventory/M_Inventory_Player.md#player-input)) | The input asset still holds the actions `Attack`, `Weapon3` and `Weapon4`; the game does not read them and the controls screen does not list them | The asset gets new IDs when it is generated, which breaks saved key bindings |
| What hides the player | Fades by a dithered material ([_Movement_Module › Cameras](../Technical_Design/Movement/_Movement_Module.md#cameras)) | Swaps to one transparent material in the object's colour | Enough for white blocks; the real art needs its own shader |
| Shields on a door's forecast | A shield for hardened, a broken one for weak ([UI_Door_Forecast](../GDD/05_UI/World/UI_Door_Forecast.md)) | The words *Hardened* and *Weak* in red and green | No icons yet |
| Sprint turning | Slightly wider than walking ([M_Sprint](../GDD/02_Systems/Movement/M_Sprint.md)) | Same turn speed | Not recorded |
| Bleed-out during a revive | Not stated | The timer waits while a teammate is reviving | Not recorded |
| Orb systems | One per realm, up to 40 orbs each | One for the whole session, up to 60 orbs | Moving it changes replication ([Dependency_Injection](../Technical_Design/Core/Dependency_Injection.md#open-technical-questions)) |

## Architecture Not Followed Yet

| Topic | Docs | Build |
| --- | --- | --- |
| Application flow | A state machine with a class per state ([Application_Architecture §4](../Technical_Design/Architectures/Application_Architecture.md#4-application-state-machine)) | `AppFlow` is one short entry point; `ISessionService` holds the session state |
| `ISessionService` | Declared in Core, with `OnPlayerJoined` ([_Networking_Module](../Technical_Design/Networking/_Networking_Module.md#architecture--implementation-approaches)) | Declared in Networking, without it |
| Version check on join | Build version and catalog hash ([Network_Architecture §7](../Technical_Design/Architectures/Network_Architecture.md#7-session-lifecycle)) | Build version only |
| Definition IDs on the wire | 16-bit index into the definition catalog ([Data_Architecture §3](../Technical_Design/Architectures/Data_Architecture.md#3-identity-and-the-definition-catalog)) | String IDs; no catalog of all definitions |
| Writing the save | Off the main thread ([Data_Architecture §6](../Technical_Design/Architectures/Data_Architecture.md#6-persistence)) | On the main thread |
| Input contexts | A context stack in a Core service ([Presentation_Architecture §3](../Technical_Design/Architectures/Presentation_Architecture.md#3-input)) | `GameplayInput` in Movement counts how many interfaces are open |
| Obtainable materials | A proposed port ([Module_Architecture §5](../Technical_Design/Architectures/Module_Architecture.md#5-ports)) | The port exists; `DoorRegistry` implements it and `OrderManager` uses it |
| UI layers | Six ([UI Composition §7](../Guidelines/UI_Composition.md#7-layers-and-sort-order)) | Four: no Window and no Overlay layer |
| Test assemblies | Two per module ([Module_Architecture §1](../Technical_Design/Architectures/Module_Architecture.md#1-assemblies)) | One for EditMode, one for PlayMode |
| Scripts without an assembly | None ([Module_Architecture §1](../Technical_Design/Architectures/Module_Architecture.md#1-assemblies)) | `Scripts/Character` and `Scripts/Physics` |
| Profiler markers | One per system ([Performance_Architecture §7](../Technical_Design/Architectures/Performance_Architecture.md#7-process)) | None |

## How the Reference Classes Are Split

The reference code in the module docs shows one class per mechanic. The build splits the larger ones, one job each:

| Class in the docs | In the build |
| --- | --- |
| `Workstation` | `Workstation` (recipe, state, jobs), `StationWork` (steps, workers, mini-game; the ritual stations use it too), `StationHands` (what a player can do), `StationStop` (what imps and links do), `StationIntake` (what fits), `StationGrip` (the short holds) |
| `GridPiece` | `GridPiece` (number, floor, place, stops) and `PieceCarry` (who carries it) |
| `FloorLinks` | `FloorLinks` (which links lie there, moving), `LinkRun` (one at work), `LinkView` and `LinkVisual` (drawing) |
| `FactorySave` | `FactorySave` (reads and writes the section) and `FloorSetup` (applies a layout) |
| `DimensionalDoor` | `DimensionalDoor` (state, options), `DoorPurchase` (a one-player hold, like emptying a backpack: `AbstractConfirmHold`) and `Expedition` (the open realm) |
| `PlayerInteractor` | `PlayerInteractor` (owner: target, prompt, button), `InteractionScanner` and `InteractionExecutor` (host: checks and executes) |
| `PlayerCarrier` | `PlayerCarrier` (hands and weapon slots), `PlayerBackpack`, `PowderCarrier` (spilling), `CarrierControls` (owner's buttons) and `LootCollector` (walking over drops) |
| `PlayerVitals` | `PlayerVitals` (health rules, downed) and `PlayerRevive` (help from teammates) |
| `MobDirector` | `MobDirector` (beasts, spawning), `MobPopulation` (who already lives there), `WaveDirector`, `RealmDrops` and `GuardianEncounter` |
| `HarvestRig` | `HarvestRig` (health, work), `RigPlanting` (the hold at the node), `RigRegister` (what stands in a realm) |
| `HordeSystem` | `HordeSystem` (network), `HordeSimulation` (host), `HordeView` and `HordeBody` (drawing) |
| `PlayerCombat` | `PlayerCombat` (which weapon attacks when), `SlotAttack` (one slot's interval), `SwordSwingAttack` and `MagicOrbAttack` (what an attack does); on screen `WeaponAttackView` and `ArcVisual` |
| `MobBrain`, `GuardianBrain` | The brain (states, movement) and `MobStrike` or `GuardianStrike` (one attack); both derive from `AbstractCreature` (body, agent) |

Others are merged or named differently:

| Class in the docs | In the build |
| --- | --- |
| `PlayerCombatController` | `PlayerCombat` |
| `TeamMember` | A field of `Health` |
| `RollGate`, `PostHitGate` | `WindowGate` |
| `CommissionOrder` | `Letter`, a struct that replicates as it is |
| `RealmPopulator`, `NodeSpawner` | Part of `RealmInstanceService` |
| `AetherDropChute` | `AetherChute` |
| `AmbusherArchetype` | A mob of the horde that is spawned dormant |

- **Not in the reference code:** the temperature-hold step, the simultaneous-strike step of the ritual, and the guardian classes.
- **In the reference code, but not in the build, because nothing used them:** `ICraftingData` (the rules read `CraftingCatalog`), `IRealmTraveler` (Exploration already references Combat and Movement, so doors and portals pass the player's `PlayerVitals`), `DownedGate`, the capability flags of movement states except `AllowsRoll`, `OnJumped`, `OnPressureLevelChanged` and the `bool` result of `Interact`. `DamageInfo` carries no hit point and no source.
- **`PlayerBindings`:** `AbstractInjectedNetworkBehaviour` does the registration.
- **`RealmState`:** holds what is rolled for one door opening (definition, seed, streams, challenge, players inside). It is registered in the scene's `RealmScope`, so the director, nodes and creatures inject it instead of receiving it as arguments. The host fills it after loading; on clients it stays empty. `RealmInstance` is the door's handle: scene, layout and that state.

## Assets That Don't Follow the Naming Rules

Rules: [Assets Naming](../Guidelines/Assets_Naming.md).

| Asset | Should be |
| --- | --- |
| `Characters/MainCharacter/MainCharacter.fbx` | `SK_Character_<Name>` in `Art/Characters/<Name>/` |
| Placeholder sounds in `Audio/Cues`, `Loops` and `Music` (`hurt.wav`) | `SFX_`, `MUS_` or `AMB_` names in `SFX/<Zone>/`, `Music/` and `Ambience/` |
| `PF_Player`, `PF_RootScope` | `PF_<Zone>_<Name>` |

## Not Built

- Steam lobby, invites and friends; global high-score ladders (both need a Steam app).
- The audio cue of a Realm Pressure level-up.
- Multi-door breaches of Prestige, blueprints, Prismatic Catalysts.
- Final models, animation, art direction and recorded sound. Every sound and track is a synthesised placeholder in `Assets/_Project/Audio`; replacing a file and keeping its name is enough.
- Weapons on the rack and in players' hands are not saved; gold, tiers, doors, stock, catalysts and Prestige are.

## Verified

- EditMode tests cover the rules against the shipped data; PlayMode tests play the real game by key press, from the menu to Prestige.
- Five tests run a second process as a client: late join, rejoin, disconnect, revive, and two realms at about 150 ms round trip with 2% loss.
- Frame time of a development build on a development Mac at 1080p, with four realms open, 150 mobs in each at the start and an awake guardian: 1.6 ms median on the main thread, 0.2 KB of garbage per frame ([Horde › Testing Notes](../Technical_Design/Exploration/Horde.md#testing-notes)).
- **State of the suites on 2026-12-28, after F1 to F8 and C1 to C6:** both pass as a whole, EditMode 223 of 223 and PlayMode 24 of 24.
- **Checked by hand while the factory part was built:** every step in a short game in Play with a save of its own (building, moving, saving, imps, links, tools, neighbours, research), and each of the eight labs until every sink had filled, then on to eleven minutes of game time.
- **Checked by hand while the combat part was built,** in short games in Play with a save of their own: all 24 modifiers on sword, wand and staff against the numbers of the sheet; waves; the arena from end to end; two processes with 150 mobs ([Horde › Testing Notes](../Technical_Design/Exploration/Horde.md#testing-notes)); treatments, forecast, rigs and baskets over three expeditions and in the save; and the campaign in three pieces: a sword made by hand, its letter and the first research; the four guardians with strong weapons and an invulnerable player, their catalysts and a restart; the ritual and a realm in Prestige.
- **Not written:** the EditMode test that simulates all eight labs ([Test_Labs](../Technical_Design/Automation/Test_Labs.md#testing-notes)).
- **Not tried since then:** a late join, two players with rigs, treatments and the new camera, and frame time with full floors.
- **Not measured:** Steam Deck and minimum-spec PC.
- **Not tested yet:** the save when a session ends, and quitting in the middle of a game.
- **Never tested:** three or four real players, a real internet connection, a physical gamepad, balance.
