# Realm Props

> The look of what stands in every realm, for whoever draws, models or prompts it.
> **Entities:** [_Prop_List](../../GDD/03_Entities/Props/_Prop_List.md) · **Look and tiers:** [Style §2](../00_Basics/Style.md#2-target-look) · **Budgets:** [3D Modeling Guidelines](../../Guidelines/Modeling_Guidelines.md)

**The same craft goes everywhere.** What the smiths brought or left is oak, iron and brass in every realm, so players always recognise the way home.

## Exit Portal

**Entity:** [E_Exit_Portal](../../GDD/03_Entities/Props/Interactive/E_Exit_Portal/E_Exit_Portal.md) · **Tier:** Set

- **Look:** a chunky frame of stone and iron on a round platform of old stone. Its surface glows a calm, warm blue: the one friendly light of a realm.
- It takes on its realm's weather (moss, ash, dust, snow) but never its colours.

**`EXIT_PORTAL`**

```text
A chunky portal frame of stone and iron on a round platform of old stone, its surface glowing a calm, warm blue: the way home.
```

## Aether Chute

**Entity:** [E_Aether_Chute](../../GDD/03_Entities/Props/Interactive/E_Aether_Chute/E_Aether_Chute.md) · **Tier:** Set

- **Look:** an oak and brass pipe as tall as a person, sunk into the ground beside the Exit Portal, with a lid.

**`AETHER_CHUTE`**

```text
Beside it an oak and brass pipe as tall as a person sinks into the ground.
```

## Resource Nodes

**Entities:** [E_Mineral_Vein](../../GDD/03_Entities/Props/Resource_Nodes/E_Mineral_Vein/E_Mineral_Vein.md), [E_Arcane_Flora](../../GDD/03_Entities/Props/Resource_Nodes/E_Arcane_Flora/E_Arcane_Flora.md) · **Tier:** Hand

The look of each ore and tree is in its realm's Props doc. For all of them:

- **Look:** each node type reads by colour from far away: a distinct hue per ore, wood or crystal, consistent with its [element colour](../00_Basics/Colour_and_Light.md#3-element-colours). Magic breaks through from inside: the glow sits in the cut, the crack or the core.
- **Model must have:** one mesh per state in the node's Behaviour & States; all states share one pivot. Damage between two states may be shown by VFX instead of a mesh of its own.

## Marks of Earlier Smiths

Set dressing that says people were here before: a broken arch and a split anvil, iron chains with links as big as a person, cranes and gangways of oak and brass, a sledge, a cart on short rails. Always oak, iron, brass and plain stone, worn and half swallowed by the realm.
