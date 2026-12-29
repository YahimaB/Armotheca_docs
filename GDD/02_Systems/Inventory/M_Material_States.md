---
id: M_Material_States
type: mechanic
system: Inventory
status: Draft
---

# Material States and Conditions

> **System:** [_Inventory_System](_Inventory_System.md) · **Technical:** [_Processing_Module › Material Rules](../../../Technical_Design/Processing/_Processing_Module.md#material-rules)

## Summary

Every material is counted in units. A unit is in one of eight states and can carry conditions on top of it. Some of this does not last: a condition fades, a paste sets, a frozen block thaws. Keeping a material as it is from the station that makes it to the station that needs it is what makes a long chain worth building.

**Contents:** [Units](#units) · [States](#states) · [Conditions](#conditions) · [Clocks](#clocks) · [Neighbours](#neighbours) · [Mishaps](#mishaps)

## Units

Every material is counted in units, whatever its state. One unit fills one container or vessel, and a recipe takes and gives whole units ([M_Resource_Processing › Recipes](../Processing/M_Resource_Processing.md#recipes)). A unit is one item, and where it can be is told in [M_Inventory](M_Inventory.md).

## States

A state is what a material is. It decides how the material is moved ([M_Material_Transport](../Processing/M_Material_Transport.md)), where it is kept ([M_Inventory](M_Inventory.md), [M_Material_Storage](M_Material_Storage.md)) and what goes wrong with it ([Mishaps](#mishaps)), so every new state is a new problem of moving and storing.

There are eight states. Seven of them are Shaped or Shapeless, and the eighth, Flame, is neither.

### Shaped

A Shaped material is a solid, or it is kept in a container that gives it a shape ([Containers](#containers)). A pixie carries it ([M_Material_Transport › Pixies](../Processing/M_Material_Transport.md#pixies)).

| State | Examples | Container |
| --- | --- | --- |
| Solid | Ore, ingot, timber, pelt, bone, crystal, plate, wire, an essence core | As is |
| Paste | Resin, amalgam, clay, slurry, glue, wax | Pot |
| Powder | Ash, flux, salts, soot, ground crystal, bone meal | Sack |
| Vapour | Smoke, steam, fumes, mist, breath | Jar |

Vapour is Shaped only once it is bound in its Jar; loose smoke drifts off ([M_Resource_Processing › Smoke](../Processing/M_Resource_Processing.md#smoke)).

### Shapeless

A Shapeless material flows and has no container of its own. A nixie carries it ([M_Material_Transport › Nixies](../Processing/M_Material_Transport.md#nixies)).

| State | Examples |
| --- | --- |
| Essence | What is drawn out of an essence core: thinner than a liquid, heavier than a gas |
| Molten | Molten metal, molten glass, lava |
| Liquid | Water, oil, sap, acid, quicksilver, an essence concentrate |

A liquid that is frozen is a solid block for as long as it stays frozen ([A Frozen Liquid](#a-frozen-liquid)).

### Flame

Flame is fire, embers, arc and cold fire. It is neither Shaped nor Shapeless: a fire stays in its hearth, and only an ember is carried, by hand ([M_Resource_Processing › Fires](../Processing/M_Resource_Processing.md#fires)).

### Containers

A paste, a powder and bound smoke are never loose. Outside a station, each unit sits in its container: a Pot, a Sack or a Jar.

- **A container gives its material a shape.** A unit in its container is Shaped, so a pixie carries it, as it carries a solid.
- **A container belongs to its unit.** It is there when the unit leaves a station and gone when the unit goes into the next one. Like every vessel it is always at hand ([M_Carry_Model › Vessels](M_Carry_Model.md#vessels)).
- **A container holds one unit.**
- **A container stops nothing that runs in the material.** A paste in its Pot still sets, and bound smoke in its Jar still thins out ([Clocks](#clocks)). A pixie never spills a Sack; a player can ([M_Carry_Model › Vessels](M_Carry_Model.md#vessels)).

What is Shapeless has no container. It stands open in a station and flows bare in a nixie's stream. A liquid or an essence waits in a Tank; molten metal has no store, so it goes straight into its next job or sets ([M_Material_Storage › What a Store Holds](M_Material_Storage.md#what-a-store-holds)). Only a player's hands need something to hold it in: a Ladle or a Phial ([M_Carry_Model › Vessels](M_Carry_Model.md#vessels)).

## Conditions

### What a Condition Is

A condition is something laid on a material, on top of its state. The material stays the same material: an ingot that is Hot is still that ingot, and when the heat is gone it is the plain ingot again. A treatment that makes a new material is not a condition ([M_Resource_Processing › Stands That Make a New Material](../Processing/M_Resource_Processing.md#stands-that-make-a-new-material)).

There are four conditions:

| Condition | What it means | How long it lasts |
| --- | --- | --- |
| Hot | Workable, glowing | It fades with time |
| Cold | Chilled or frozen; brittle, preserved | It fades with time |
| Charged | Holds energy | It fades with time |
| Sealed | Its other conditions no longer fade | For good: nothing takes a seal off |

### Why Conditions Matter

- **A recipe can ask for one.** A Blade is hammered from a blade metal that is Hot, and from no other.
- **They make the layout matter.** Three conditions fade with time ([Clocks](#clocks)), so what gives them has to stand near what needs them. A faded condition only costs the step again: the material is the plain one and gets its condition anew.
- **Sealing is the way out.** A Sealed material keeps its conditions, so it can travel as far as the team likes.

### Where Conditions Are Used

- **In recipes.** A recipe names the conditions its inputs carry and takes exactly those, apart from Sealed, which never gets in the way.
- **In the names of materials.** Most materials with a condition that the technology tree uses have a name and a row of their own: a Glowing Ingot is an Iron Ingot that is Hot, a Charged Shard is a Shard that is Charged ([_Item_List › Made Materials](../../03_Entities/Items/_Item_List.md#made-materials)). Where one has none, the recipe says it, as in "Cast Steel made Hot".
- **In weapon modifiers.** Some modifiers are made from such a material: Shock from a Charged Shard ([M_Weapon_Modifiers](../Crafting/M_Weapon_Modifiers.md)).

Which station lays each condition: [M_Resource_Processing › Stands That Lay a Condition](../Processing/M_Resource_Processing.md#stands-that-lay-a-condition). When the team gets each one: [M_Research](../Progression/M_Research.md).

### Exclusions

Hot and Cold exclude each other: the new one takes the place of the old one. The other conditions can lie on one material together.

## Clocks

### One Clock per Material

A material has one clock, and it runs out in one of four ways. No material of the tree has two of them at once, so a player watches one thing per item.

- A material that is Hot, Cold or Charged loses that condition. A frozen block is Cold, so it thaws on this clock.
- A paste and a molten metal set.
- Bound smoke thins out.
- An ember dies ([M_Resource_Processing › Embers](../Processing/M_Resource_Processing.md#embers)).

### When the Clock Runs

The clock starts when the material is taken away from the station that made it so. From then on it runs everywhere: in the hands, in the backpack ([M_Carry_Model](M_Carry_Model.md#rules)), in a wisp, in a store, on the floor and at the station that waits for the material.

Which place lets a clock run and which does not: [M_Inventory › The Inventories](M_Inventory.md#the-inventories).

### When the Clock Does Not Run

- On the station that gave the condition or made the paste, the metal or the bound smoke.
- In a Lidded Pot, for a paste; it starts anew when the paste is taken out. No store holds up a condition that fades ([M_Material_Storage › What a Store Holds](M_Material_Storage.md#what-a-store-holds)).
- In a nixie's stream ([M_Material_Transport › The Stream](../Processing/M_Material_Transport.md#the-stream)).
- On anything Sealed.
- Once a job with the material has begun: then it has stopped for good.

### A Frozen Liquid

A liquid that is frozen is a block: it is carried like a solid, fits into a backpack and needs no Phial, until it thaws. A frozen block that is Sealed as well never thaws by itself and has to be thawed at the Thaw Font ([M_Resource_Processing › What a Stand Takes](../Processing/M_Resource_Processing.md#what-a-stand-takes)).

## Neighbours

One material must not stand beside a fire: Blasting Powder. This is about stations and stores; which of them are neighbours: [M_Station_Building › Neighbours](../Processing/M_Station_Building.md#neighbours).

- Blasting Powder beside a lit fire bursts. It does not happen at once: it takes a few seconds, and moving either of the two away, or taking the unit into the hands, saves it.
- Blasting Powder that is spilled or dropped bursts as well.
- A burst throws back players and loose items around it. It hurts nobody, and the unit is gone.

## Mishaps

A mishap costs time, not rare things. Only what the workshop can always make again is truly lost: smoke, bound smoke that faded, a burst unit of powder, a thawed block left on the floor.

| What happened | What is left | How it is put right |
| --- | --- | --- |
| A paste or a molten metal set | A hard lump, carried like a solid | It is softened or melted again at the station that made it |
| A powder was spilled | A pile on the floor | It is swept back into a Sack |
| A condition faded | The plain material | It gets the condition again |
| Bound smoke faded | Nothing | Not at all: smoke is free |
| Blasting Powder burst | Nothing | A new unit is made |
| A frozen block thawed | Its liquid; nothing if it lay on the floor | The liquid is frozen again |

What brings a mishap about in the hands: [M_Carry_Model › Vessels](M_Carry_Model.md#vessels). A fire that went out: [M_Resource_Processing › Fires](../Processing/M_Resource_Processing.md#fires).

## Tunable Parameters

Values: [Inventory › Clocks](../../06_Balancing/Inventory.md#clocks); for Burst, [Processing › Transport](../../06_Balancing/Processing.md#transport)

| Parameter | Meaning |
| --- | --- |
| Fade time | How long Hot, Cold and Charged last once the material leaves its source; a frozen block thaws on the clock of Cold |
| Set time | How long a paste stays soft in a Pot and a metal molten in a Ladle |
| Smoke life | How long bound smoke lasts in its Jar |
| Neighbour time | How long Blasting Powder holds out beside a lit fire |
| Burst | How far bursting Blasting Powder throws things |

## Feedback

A condition shows on the material itself: a glow for Hot, frost for Cold, sparks for Charged.

A material that is about to set, fade or thaw shows it before it happens: a paste skins over, a ladle dims, bound smoke thins. Blasting Powder that is about to burst shows it for the seconds it holds out.

## Dependencies

- [M_Resource_Processing](../Processing/M_Resource_Processing.md): the stations that lay conditions and the recipes that ask for them.
- [M_Research](../Progression/M_Research.md): when the team gets each state and condition.
- [M_Material_Transport](../Processing/M_Material_Transport.md): how each state is moved.
- [M_Material_Storage](M_Material_Storage.md): the stores each state waits in.
- [M_Carry_Model](M_Carry_Model.md): the hands and the backpack, where a clock goes on.
- [M_Station_Building](../Processing/M_Station_Building.md): the grid that decides what is a neighbour.

## Used By

- [F02_Weapon_Crafting](../../01_Features/F02_Weapon_Crafting.md)

## Open Questions

- An essence is neither quite a liquid nor a gas, but no rule tells it from a liquid yet: it has no clock and no mishap of its own, it is carried in a Phial and waits in a Tank.
- Play decides whether Blasting Powder beside a fire is a puzzle or a nuisance; the few seconds a unit holds out are a first guess.
