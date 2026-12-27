# Implementation Status

> Part of the [Development Roadmap](Development_Roadmap.md) · Values: [Balancing](../GDD/06_Balancing/Combat.md) · Modules: [_Module_Map](../Technical_Design/_Module_Map.md)

**State of:** 2026-12-13, `master`: version 0.04.00 plus the six dependency-injection containers, the UI without presenters and the split gameplay classes (structure only, no change in play intended). The whole campaign can be played in white blocks, from the first letter to the Uber-Weapon and Prestige. No final art, no Steam, no playtests yet. The branch `prototype/void-factory` adds the [Void Factory](Prototype_Void_Factory.md) and the [Void Merchant](../GDD/02_Systems/Progression/M_Void_Merchant.md); both are on `master` since; this document covers them only where a row below names them. **The design of 2026-12-26 to 2026-12-28 is being built** after the [Build Plan](Build_Plan_Factory_And_Combat.md). Done: F1 to F6. The tree is there as data, and all 42 stations are prefabs with their models, recipes, fires and leftovers; the five of Tier I stand in the hall and make a sword by hand. Vessels, clocks and stores work, and all 24 modifiers can be made and worked in. Until research comes (F7) every recipe is available. Stations and stores are built, moved and taken down on the hall's floor and in four void rooms, and every floor is saved. Imps, Bound Tools, links and the rules for neighbours work: a void room makes Cast Steel and Blasting Powder without a player.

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
| What tiers unlock (cut design) | Stations, doors, rooms | Doors, the Tower of Void Rooms (Tier 2), the way along the horn to the Crucible Hall (Tier 3), clients, arena gates | Replaced by research in F7 |
| Rune Lift | The only way up the tower ([L00_Workshop](../GDD/04_Locations/L00_Workshop/L00_Workshop.md#layout)) | Not built: a violet mark on the tower's floor; the upper walkways are scenery | No mechanic doc yet ([_Prop_List › Gaps](../GDD/03_Entities/Props/_Prop_List.md#gaps)) |
| Doors in the tower | Eight per level | Eight slots round the ground level; a door with its hatch only for each void room that exists, so four | Four void rooms are defined; the upper levels wait for the Rune Lift |
| The hall's look | Stations stand where the team builds them | The art scene still holds the stations and shelves of the old design; the generated scene stops drawing them, but their lights stay on | The art scene is not generated |
| Crucible Hall's horn | The tip floats apart and drifts back at Tier 3 ([L00_Workshop › Layout](../GDD/04_Locations/L00_Workshop/L00_Workshop.md#layout)) | The horn is whole; a tier barrier stands at the break | Needs a reconstruction moment that is not designed yet |
| Player leaves during the ritual | Open question | The phase goes on with whoever is left | Player count is read at every phase start and strike |
| Wielding the Uber-Weapon | Open question | No; it floats above the crucible | Left for design |
| Emergency Tokens | Spent on instant workshop buffs ([M_Currencies](../GDD/02_Systems/Progression/M_Currencies.md)) | Counted and saved, no use yet | The docs don't say which buffs |
| Letter Commission Board | A World Space interface on the 3D board ([UI_Letter_Commission_Board](../GDD/05_UI/World/UI_Letter_Commission_Board.md)) | A full screen, `PF_UI_LetterBoard_Screen` | Not recorded |
| Letter board keys | Space or A pins, E or X dispatches ([UI_Letter_Commission_Board](../GDD/05_UI/World/UI_Letter_Commission_Board.md)) | On-screen buttons only | Not recorded |
| Letter dossier | Shows the penalty, the number behind the quality tier and the Flawless bonus | None of the three | Not recorded |
| Rejection messages | Name the required and the delivered quality ([UI_Letter_Commission_Board](../GDD/05_UI/World/UI_Letter_Commission_Board.md)) | Short general messages | Not recorded |
| Letter alert | A sound and a screen effect for SOS letters that run out ([UI_Letter_Commission_Board](../GDD/05_UI/World/UI_Letter_Commission_Board.md)) | The timer of every letter turns red | Not recorded |
| Flux | A chance-based extra of ore veins ([M_Harvesting](../GDD/02_Systems/Exploration/M_Harvesting.md)) | No such item | Not recorded |
| Handing items over | Directly to a teammate ([M_Instant_Interaction](../GDD/02_Systems/Interaction/M_Instant_Interaction.md)) | Only by dropping or placing them | Not recorded |
| Attacks | Every weapon in the two slots attacks by itself in a realm; no attack button ([M_Auto_Attack](../GDD/02_Systems/Combat/M_Auto_Attack.md)) | The attack button swings or casts the weapon in the hands | The design changed on 2026-12-26 |
| Element effects | A weapon's treatment leaves a status on every target ([M_Element_Effects](../GDD/02_Systems/Combat/M_Element_Effects.md)) | Treatments are worked in and wear off with expeditions; in a fight they do nothing before C2 | Built in steps |
| Station building | Only researched stations ([M_Station_Building](../GDD/02_Systems/Processing/M_Station_Building.md)) | All of them can be built before F7 | Built in steps |
| Smoke nobody catches | A wisp rises ([_Automation_Module › Neighbours](../Technical_Design/Automation/_Automation_Module.md#neighbours)) | It is gone without a picture | Not built yet |
| Void rooms | The first free with the Spirit Stand, three more for gold ([M_Research](../GDD/02_Systems/Progression/M_Research.md#what-the-workshop-tiers-gated)) | Four rooms, all from workshop Tier 2 on, the first for 500 gold | Conditions come with F7 |
| Weapon modifiers | Change how a weapon fights ([M_Weapon_Modifiers](../GDD/02_Systems/Crafting/M_Weapon_Modifiers.md)) | Made, worked in, named and shown; no effect in a fight before C2 | Built in steps |
| Progression | Research in a technology tree, paid with pattern weapons ([M_Research](../GDD/02_Systems/Progression/M_Research.md)) | Three workshop tiers bought with gold at the upgrade ledger ([M_Workshop_Tiers](../GDD/02_Systems/Progression/M_Workshop_Tiers.md)) | The design changed on 2026-12-27 |
| Weapon slots | Two: one sword, one wand or staff ([M_Carry_Model](../GDD/02_Systems/Interaction/M_Carry_Model.md)) | Four: two swords, two wands | The design changed on 2026-12-27 |
| Wand and staff | A fast orb that stops, a slow one that passes through ([M_Magic_Orb](../GDD/02_Systems/Combat/M_Magic_Orb.md)) | The same orb | The design changed on 2026-12-28 |
| Armour, critical hits, big enemies | [M_Hit_Rules](../GDD/02_Systems/Combat/M_Hit_Rules.md) | None | The design changed on 2026-12-28 |
| Mobs | Mites, shellbacks and spitters in every realm ([_Mob_Roster](../GDD/03_Entities/Mobs/_Mob_Roster.md)) | Two Minor Fauna and two beasts | The design changed on 2026-12-28 |
| Letters | Name a treatment, a Shape or an Action the team has researched; clients by reputation ([M_Commission_Criteria](../GDD/02_Systems/Orders/M_Commission_Criteria.md)) | Type, quality and stock only: no modifier can be made yet; clients by workshop tier | The design changed on 2026-12-27 and 2026-12-28 |
| Test labs | Eight tier labs and a combat arena ([Test_Labs](../Technical_Design/Automation/Test_Labs.md)) | None; a sandbox start unlocks everything | Not built yet |
| Forecast and rigs | A door forecasts its horde; planted rigs send raws home ([M_Horde_Forecast](../GDD/02_Systems/Exploration/M_Horde_Forecast.md), [M_Harvest_Rigs](../GDD/02_Systems/Exploration/M_Harvest_Rigs.md)) | Neither | The design changed on 2026-12-27 |
| Hordes | Waves of Minor Fauna around every player, up to 150 alive in a realm ([M_Mob_Spawning](../GDD/02_Systems/Exploration/M_Mob_Spawning.md)) | Groups in spawn zones and wandering spawns, up to 20 alive in a realm | The design changed on 2026-12-26; needs the horde system of [Horde](../Technical_Design/Exploration/Horde.md) |
| Minor Fauna | Hurt by touch and drop by chance ([_Mob_Roster](../GDD/03_Entities/Mobs/_Mob_Roster.md#shared-rules)) | Telegraphed lunge or hop, guaranteed main drop | The design changed on 2026-12-26 |
| Realm camera | High and fixed inside realms ([M_Realm_Camera](../GDD/02_Systems/Exploration/M_Realm_Camera.md)) | Third person everywhere | The design changed on 2026-12-26 |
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
| `MobDirector` | `MobDirector` (AI loop, drops), `MobPopulation` (who spawns where and when) and `GuardianEncounter` |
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
| `AmbusherArchetype` | Chasers that are spawned dormant |

- **Not in the reference code:** the temperature-hold step, the simultaneous-strike step of the ritual, and the guardian classes.
- **In the reference code, but not in the build, because nothing used them:** `ICraftingData` (the rules read `CraftingCatalog`), `IRealmTraveler` (Exploration already references Combat and Movement, so doors and portals pass the player's `PlayerVitals`), `DownedGate`, the capability flags of movement states except `AllowsRoll`, `OnJumped`, `OnPressureLevelChanged` and the `bool` result of `Interact`. `DamageInfo` carries no hit point and no source.
- **`PlayerBindings`:** `AbstractInjectedNetworkBehaviour` does the registration.
- **`RealmState`:** holds what is rolled for one door opening (definition, seed, streams, challenge, players inside). It is registered in the scene's `RealmScope`, so the director, nodes and creatures inject it instead of receiving it as arguments. The host fills it after loading; on clients it stays empty. `RealmInstance` is the door's handle: scene, layout and that state.

## Assets That Don't Follow the Naming Rules

Rules: [Assets Naming](../Guidelines/Assets_Naming.md).

| Asset | Should be |
| --- | --- |
| `Data/Progression/Tier_01` to `Tier_03` | `ShopTier_<Name>` |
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
- Frame time of a development build on a development Mac at 1080p, with four realms open, 20 mobs and an awake guardian: 1.7 ms median on the main thread, 0.9 KB of garbage per frame.
- **Not measured:** Steam Deck and minimum-spec PC.
- **Not tested yet:** the save when a session ends, and quitting in the middle of a game.
- **Never tested:** three or four real players, a real internet connection, a physical gamepad, balance.
