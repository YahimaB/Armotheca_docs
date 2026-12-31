# The Workshop: Props

> The look of the workshop's stations and devices, for whoever draws, models or prompts them.
> **Scene:** [L00_Scene](L00_Scene.md) · **Entities:** [_Prop_List](../../../GDD/03_Entities/Props/_Prop_List.md) · **Tiers:** [Style §2](../../00_Basics/Style.md#2-target-look) · **Budgets:** [3D Modeling Guidelines](../../../Guidelines/Modeling_Guidelines.md)

No concept picture of a single prop yet; the pieces below come from the scene prompts. All of them are modelled: [Built Models](#built-models).

## Workstations

Hand tier. The forge, the anvil, the quenching basin, the lathe, the carving bench, the extractor and the distiller were cut from the design on 2026-12-27; their pieces and models stay until the [stations of the technology tree](#stations-of-the-technology-tree) have looks of their own. For all of them:

- **Look:** workstations are hero objects: the largest key details in the workshop and a unique silhouette per station, so players tell them apart across the room.
- **Model must have:**
  - Sockets and interaction points as named empties (`Socket_Input`, `Socket_Output`, `Interact_Point`) for the interaction system.
  - Moving parts (bellows, lathe chuck, mallet, valves) as separate objects named `Part_<Name>`, each with its own pivot, so they can be animated.

**`STATION_FORGE`** · [E_Smelting_Forge](../../../GDD/03_Entities/Props/Workstations/E_Smelting_Forge/E_Smelting_Forge.md)

```text
a squat smelting forge of rounded blue-grey stone carved with sigils, under a heavy iron hood, white-orange heat in its mouth. Big leather bellows in an oak frame rise and fall by themselves
```

**`STATION_ANVIL`** · [E_Anvil](../../../GDD/03_Entities/Props/Workstations/E_Anvil/E_Anvil.md)

```text
a heavy anvil, dark except for its face, which is bright from striking
```

**`STATION_QUENCHING_BASIN`** · [E_Quenching_Basin](../../../GDD/03_Entities/Props/Workstations/E_Quenching_Basin/E_Quenching_Basin.md)

```text
a stone basin of dark water with a faint violet glow deep inside and steam curling above it
```

**`STATION_ASSEMBLY_BENCH`** · [E_Assembly_Bench](../../../GDD/03_Entities/Props/Workstations/E_Assembly_Bench/E_Assembly_Bench.md)

```text
one long oak bench with brass edges, standing on a round crystal window ringed with glowing violet sigils
```

**`STATION_GREAT_CRUCIBLE`** · [E_Great_Crucible](../../../GDD/03_Entities/Props/Workstations/E_Great_Crucible/E_Great_Crucible.md): as it stands in the ruined Crucible Hall, before it is restored.

```text
a great crucible of black iron, cold and dark
```

Not described yet: [E_Woodworking_Lathe](../../../GDD/03_Entities/Props/Workstations/E_Woodworking_Lathe/E_Woodworking_Lathe.md), [E_Carving_Bench](../../../GDD/03_Entities/Props/Workstations/E_Carving_Bench/E_Carving_Bench.md), [E_Arcane_Extractor](../../../GDD/03_Entities/Props/Workstations/E_Arcane_Extractor/E_Arcane_Extractor.md), [E_Purity_Distiller](../../../GDD/03_Entities/Props/Workstations/E_Purity_Distiller/E_Purity_Distiller.md).

## Stations of the Technology Tree

Hand tier. The 31 stations the team researches ([_Prop_List](../../../GDD/03_Entities/Props/_Prop_List.md#stations-of-the-technology-tree)). The rules for all workstations above hold for them too.

- **Look:** a station's kind decides its base shape, so a new station is read at first sight.

  | Kind | Base shape | Shows what it does by |
  | --- | --- | --- |
  | Maker | Its own silhouette, one per station | One magical touch that does the work: a living coal, a rune eye, a stone maw |
  | Mixer | A round-bellied vessel | A swirl above it |
  | Stand | A stone plinth, the same for all eight | The sign of its condition floating above the plinth |
  | Circle | A rune circle on the floor, without a body | The change shown above it: what goes in and what comes out |

- Magic does the work: no gears, pistons or belts. A real tool is still recognisable in every station (a kiln, an anvil, a cauldron, a loom).
- No station has a roof, a hood or a flue: the rooms have no ceiling ([M_Material_Processing › Smoke](../../../GDD/02_Systems/Processing/M_Material_Processing.md#smoke)).
- An icon of every station, drawn for the picture of the tree: [Technology tree](../../../GDD/02_Systems/Progression/Technology_Tree.png).

The look and the prompt piece of each station: [L00_Stations](L00_Stations.md).

## Magic Door

**Entity:** [E_Magic_Door](../../../GDD/03_Entities/Props/Interactive/E_Magic_Door/E_Magic_Door.md) · **Tier:** Set · **Reference:** [AF_4](../../00_Basics/References/Alchemy_Factory/AF_4.jpg)

- **Model must have:**
  - The frame only; the portal surface, swirl and rune animation are VFX and shader work.
  - An emission mask on the runes, so the door can light up per state in [E_Magic_Door › Behaviour & States](../../../GDD/03_Entities/Props/Interactive/E_Magic_Door/E_Magic_Door.md#behaviour--states).
  - Space on the frame for a price plaque and for the names of expedition members (both world-space UI).

**`MAGIC_DOORS`**: the four doors of the Threshold of Portals.

```text
four pointed stone arches side by side, a third of the wall's height, with dark iron bands and deep-cut sigils burning from inside. Under each hangs a surface like slowly rippling water showing a real place: a black-green forest in sickly lime light; a volcanic chasm with a river of orange lava; floating indigo rocks below a broken moon with golden rings. The fourth is closed: dark stone, its sigils a faint trace, a small brass plaque on its frame. Motes of each world's light drift out through the arches.
```

**`PORTAL_BASKET`**: receives what the [E_Aether_Chute](../../../GDD/03_Entities/Props/Interactive/E_Aether_Chute/E_Aether_Chute.md) sends.

```text
a shallow wooden basket with iron bands
```

## Mailbox Nexus

**Entity:** [E_Mailbox_Nexus](../../../GDD/03_Entities/Props/Interactive/E_Mailbox_Nexus/E_Mailbox_Nexus.md) · **Tier:** Hand

**`MAILBOX_NEXUS`**

```text
the mailbox: a slim, straight brass post as tall as a door, with a round glass hatch on top
```

## Tower of Void Rooms

No entity docs yet ([_Prop_List › Gaps](../../../GDD/03_Entities/Props/_Prop_List.md#gaps)). The door as seen from inside a void room: [Void_Room_Props](../Void_Room/Void_Room_Props.md).

**`VOID_DOOR_LIT`**

```text
their surfaces are clear like glass, each showing a different small room hanging in the dark, a busy little workshop lit by amber lanterns, where small pot-bellied red imps with ember eyes carry ingots and blades.
```

**`RUNE_LIFT`**

```text
the lift: a round platform of see-through violet light with a ring of glowing sigils, as wide as the open middle of the tower, its edge meeting the walkway, casting violet light onto the walkways around it
```

## Built Models

Every prop of the workshop is our own model, shaped after pictures 08 to 12 where they show it and after the pieces above where they do not. Sources: `Sources/Models/E_<Name>/` for entities, `Sources/Models/L00_Workshop/` for the rest. In Unity: `Art/Shop/Workstations/<Name>/` and `Art/Shop/Props/<Name>/`. Surfaces are clean, one calm tone per material, baked per prop.

| Prop | Model | As built |
|---|---|---|
| `STATION_FORGE` | `SmeltingForge` | Round hearth of about 200 cut stones on a plinth with a wood store, a row of small sigils on the base, riveted iron hood, round flue pipe with an elbow to the wall; `Part_Bellows` in an oak frame |
| `STATION_ANVIL` | `Anvil` | Stands on a round, split block of oak with an iron hoop, face 0.95 m high |
| `STATION_QUENCHING_BASIN` | `QuenchingBasin` | Deep, thick-walled stone tub 2 m across with a heavy rim on a foot ring; the violet liquid is its own object |
| `STATION_ASSEMBLY_BENCH` | `AssemblyBench` | Brass ring let into the top with `Part_Lock` beside it |
| `STATION_GREAT_CRUCIBLE` | `GreatCrucible` | Riveted plates on three legs, broken rim, trunnions |
| Woodworking lathe | `WoodLathe` | Oak bed on trestles, brass `Part_Chuck`, `Part_Flywheel`, `Part_Treadle` |
| Carving bench | `CarvingBench` | Thick top on splayed trestles, leather-lined `Part_Clamp`, chisel rack, `Part_Mallet` |
| Arcane extractor | `ArcaneExtractor` | Stone mortar with twelve cut sigils, iron `Part_Pestle` on an arm, `Part_Crystal` in brass claws |
| Purity distiller | `PurityDistiller` | Copper pot still with swan neck, coil and flask on an oak table; two `Part_Valve` wheels, a thermometer dial |
| Catalyst pedestals | `CatalystPedestal` | Four stone pedestals with brass dishes, one sigil each |
| Upgrade ledger, void bin | `UpgradeLedger`, `VoidBin` | Lectern with a book whose lines glow; black iron tub with a violet surface |
| `MAGIC_DOORS` | `MagicDoor` | Pointed arch of plain, chunky blocks with iron clasps, without sigils; behind the portal's surface stands the closed door of dark iron with bands and a brass plate. The realm's view, its rim of light and the opening are the shader `Armotheca/Portal` on the surface |
| `PORTAL_BASKET` | `PortalBasket` | Tub 0.84 m across and 0.5 m high, two staves as handles; `PortalBasket_Ore` is a heap for it |
| `MAILBOX_NEXUS` | `MailboxNexus` | 2.44 m brass post, round `Part_Hatch` with a lit glass disc, `Part_Flap` letter slot |
| Void-room door | `VoidRoomDoor` | Round-headed frame with a brass sigil band; a separate stone slab for a waiting door |
| Merchant's cart | `MerchantCart`, `StallLantern`, `BalanceScale`, `Birdcage`, `Hourglass`, `LogBundle`, `CrystalDish` | As picture 11: canopy in indigo with one large gold ring to a panel; without the sword and the imp |
| The [stations of the technology tree](L00_Stations.md): 31 models | One folder per station, named by the station's name without spaces: `CinderKiln` to `HourglassStand` | Built for the game on 2026-12-29 after the concept pictures 13 to 54: hand-cut stone, black iron, oak, brass and fired clay from the workshop's material families, one 2048 texture set each (the Emberheart Forge two, the circles 1024), 700 to 14,500 triangles with two coarser levels, `COL_` boxes. A station with several works has one `Part_Sign_<Work>` and `Part_Slit_<Work>` for each ([L00_Stations](L00_Stations.md)). Moving parts keep their names: `Part_Hammer`, `Part_Billet`, `Part_Chisel`, `Part_Emberheart`, `Part_Cinders`, `Part_Bar`, `Part_Wire`, `Part_Stamp`, `Part_Ghost`, `Part_Drop`, `Part_Blade`, `Part_Swirl`, `Part_Crystal`, `Part_Shuttle`, `Part_Wisp`, `Part_Feathers`, `Part_Quill`, `Part_Lens`, `Part_Pane`, `Part_ShardLeft`, `Part_ShardRight`, `Part_Ice`, `Part_Drops`, `Part_Slime`, `Part_Sword`, `Part_Twine`, `Part_Jaw`, `Part_Sign` on a stand. The Rune Anvil is the workshop's anvil with a rune and a hammer. Clear glass (Spirit, Prism, Ward and Hourglass Stand, Essence Alembic, Sand Hearth) is a second material `M_Shop_<Name>_Glass`. Built by `build_stands.py` and `build_stations.py` in `Sources/Models/L00_Workshop/Blender/`, pictures in `Sources/Models/L00_Workshop/Review/Stands/` and `Review/Stations_Built/` |
| Vessels, links and storages of [M_Material_Transport](../../../GDD/02_Systems/Processing/M_Material_Transport.md) | In `Art/Shop/Props/`: `EmberPot`, `Pot`, `Ladle`, `Sack`, `Phial`, `Jar`; `Channel`, `Hopper`, `Pipe`, `Pipe_Corner`; `Rack`, `LiddedPot`, `Bin`, `Tank` | First playable pass of 2026-12-28, built like the stations; no look is written for them yet. A vessel's pivot is its grip, with an empty `Rest_Point` under its base; what it holds is `Part_Content`, white, for the game to colour or hide. A link piece is 1 m long. A storage has the sockets of a station; the Rack takes 2 x 1 cells, the others 1 x 1 |
| Dressing | `ToolRail`, `ToolRack`, `IngotStack`, `OreHeap_Iron`, `OreHeap_Copper`, `Barrel`, `Crate`, `Crate_Long`, `Bucket`, `Chest`, `WickerBasket`, `StorageBin`, `Stool`, `Bookshelf`, `Cabinet`, `CandleStand`, `WallLantern`, `BladeRack`, `Dummy`, `Boulder` | Set and Hand tier; no finished weapons on the racks |

The models put the look first: several pass the triangle and texture limits of the [3D Modeling Guidelines](../../../Guidelines/Modeling_Guidelines.md) ([Open Questions](../../../Guidelines/Modeling_Guidelines.md#10-open-questions)).

