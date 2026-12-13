# Implementation Status

> Part of the [Development Roadmap](Development_Roadmap.md) · Values: [Balancing](../GDD/06_Balancing/Combat.md) · Modules: [_Module_Map](../Technical_Design/_Module_Map.md)

**State of:** 2026-12-13, `master`: version 0.04.00 plus the six dependency-injection containers, the UI without presenters and the split gameplay classes (structure only, no change in play intended). The whole campaign can be played in white blocks, from the first letter to the Uber-Weapon and Prestige. No final art, no Steam, no playtests yet.

## Versions

| Version | Marked by | Content |
| --- | --- | --- |
| 0.00.01 | tag | Main menu, settings, lobby, two portal worlds, gathering, crafting |
| 0.01.00 | tag | Combat, magic, mobs, core crafting, letters and gold |
| 0.02.00 | tag | Realm pressure, drop-chute, five clients, co-op hardening |
| 0.03.00 | tag | Four realms, Apex Guardians, workshop tiers, door purchases, saving |
| 0.04.00 | tag | Ritual, victory, Prestige, sound, particles, remapping, colour options |

## Where the Build Differs From the Docs

| Topic | Docs | Build | Why |
| --- | --- | --- | --- |
| Sessions | Steam lobby and transport | LAN search and direct address over UDP, behind the same `ILobbyProvider` | Needs a Steam app and SDK |
| Stations by tier | Lathe and Extractor at Tier 2, Basins at Tier 3 | All stations from the start | [Phase 1](Phase_1_Core_Loop.md) needs the full crafting loop at Tier 1 |
| What tiers unlock | Stations, doors, rooms | Doors, side wings, clients, arena gates, the crucible | Follows from the row above |
| Apex Arena gate | Open question | Opens at Tier 3 in every realm | Simplest reading of [_World_Map](../GDD/04_Locations/_World_Map.md) |
| First weapon | Not stated | Every player starts with an Iron Bog Oak Sword | Nobody can fight before the first craft otherwise |
| Player leaves during the ritual | Open question | The phase goes on with whoever is left | Player count is read at every phase start and strike |
| Wielding the Uber-Weapon | Open question | No; it floats above the crucible | Left for design |
| Emergency Tokens | Earned from SOS letters | Counted and saved, no use yet | The docs give them none |
| Orb systems | One per realm | One for the whole session, so its cap is shared | Moving it changes replication ([Dependency_Injection](../Technical_Design/Core/Dependency_Injection.md#open-technical-questions)) |

## How the Reference Classes Are Split

The reference code in the module docs shows one class per mechanic. The build splits the larger ones, one job each:

| Class in the docs | In the build |
| --- | --- |
| `Workstation` | `Workstation` (items, recipe, options) and `StationWork` (steps, workers, mini-game); the ritual stations use `StationWork` too |
| `DimensionalDoor` | `DimensionalDoor` (state, options), `DoorPurchase` (a one-player hold, like emptying a backpack: `AbstractConfirmHold`) and `Expedition` (the open realm) |
| `PlayerInteractor` | `PlayerInteractor` (owner: target, prompt, button), `InteractionScanner` and `InteractionExecutor` (host: checks and executes) |
| `PlayerCarrier` | `PlayerCarrier` (what is carried), `CarrierControls` (owner's buttons) and `LootCollector` (walking over drops) |
| `PlayerVitals` | `PlayerVitals` (health rules, downed) and `PlayerRevive` (help from teammates) |
| `MobDirector` | `MobDirector` (AI loop, drops), `MobPopulation` (who spawns where and when) and `GuardianEncounter` |
| `MobBrain`, `GuardianBrain` | The brain (states, movement) and `MobStrike` or `GuardianStrike` (one attack); both derive from `AbstractCreature` (body, agent) |

The reference code also shows members the build does without, because nothing used them: `ICraftingData` (the rules read `CraftingCatalog`), `IRealmTraveler` (Exploration already references Combat and Movement, so doors and portals pass the player's `PlayerVitals`), `DownedGate`, the capability flags of movement states except `AllowsRoll`, `OnJumped`, `OnPlayerLeft`, `OnPressureLevelChanged` and the `bool` result of `Interact`. `DamageInfo` carries no hit point and no source, `WindowGate` also covers the moment after a hit, and ambushers are chasers that are spawned dormant. Registration with `PlayerBindings` is done by `AbstractInjectedNetworkBehaviour`.

What is rolled for one door opening (definition, seed, streams, challenge, players inside) is a `RealmState` registered in the scene's `RealmScope`, so the director, nodes and creatures inject it instead of receiving it as arguments. The host fills it after loading; on clients it stays empty. `RealmInstance` is the door's handle: scene, layout and that state.

---

## Not Built

- Steam lobby, invites and friends; global high-score ladders (both need a Steam app).
- The audio cue of a Realm Pressure level-up.
- Multi-door breaches of Prestige, blueprints, Prismatic Catalysts.
- Final models, animation, art direction and recorded sound. Every sound and track is a synthesised placeholder in `Assets/_Project/Audio`; replacing a file and keeping its name is enough.
- Weapons on the rack and in players' hands are not saved; gold, tiers, doors, stock, catalysts and Prestige are.

## Checks

- EditMode tests cover the rules against the shipped data; PlayMode tests play the real game by key press, from the menu to Prestige.
- Five tests run a second process as a client: late join, rejoin, disconnect, revive, and two realms at about 150 ms round trip with 2% loss.
- Frame time of a development build on a development Mac at 1080p, with four realms open, 20 mobs and an awake guardian: 1.7 ms median on the main thread, 0.9 KB of garbage per frame. Steam Deck and minimum-spec PC are not measured.
- Last full run: 2026-12-13, after the split of the gameplay classes above, two clean-ups and the switch to field injection. All 79 EditMode and 24 PlayMode tests pass.
- Never tested: three or four real players, a real internet connection, a physical gamepad, balance.

## Working on It

- **Armotheca › Rebuild Greybox** writes data assets, prefabs and scenes from code in `Scripts/Editor/Greybox`. Change greybox content there; edits to the generated assets are overwritten.
- **Armotheca › Build Test Client** builds the second player. Start it with `-join 127.0.0.1` to play along, or with `-bot perf` to measure the frame time.
