# The Workshop: Props

> The look of the workshop's stations and devices, for whoever draws, models or prompts them.
> **Scene:** [L00_Scene](L00_Scene.md) · **Entities:** [_Prop_List](../../../GDD/03_Entities/Props/_Prop_List.md) · **Tiers:** [Style §2](../../00_Basics/Style.md#2-target-look) · **Budgets:** [3D Modeling Guidelines](../../../Guidelines/Modeling_Guidelines.md)

No concept picture of a single prop yet; the pieces below come from the scene prompts.

## Workstations

Hand tier. For all of them:

- **Look:** workstations are hero objects: the highest detail in the workshop, with a unique silhouette per station so players tell them apart across the room.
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
