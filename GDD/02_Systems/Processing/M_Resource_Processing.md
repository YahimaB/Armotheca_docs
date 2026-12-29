---
id: M_Resource_Processing
type: mechanic
system: Processing
status: Draft
---

# Resource Processing (Stations and Chains)

> **System:** [_Processing_System](_Processing_System.md) · **Technical:** [_Processing_Module › Stations](../../../Technical_Design/Processing/_Processing_Module.md#stations)

## Summary

Raw materials from the realms pass through chains of stations and become the materials that weapons and their modifiers are made from. Each station does one kind of thing to a material, some of them need a fire that has to be fed, and old materials keep going into new ones ([M_Research](../Progression/M_Research.md#rules)).

**Contents:** [Station Kinds](#station-kinds) · [Stands](#stands) · [Chains](#chains) · [Buffers](#buffers) · [Outputs](#outputs) · [Fires](#fires) · [Hands and Helpers](#hands-and-helpers) · [Components](#components)

## Station Kinds

A station takes units of material, does one thing to them and gives a product. Every station is one of four kinds. A kind always works the same way, so a new station is understood at first sight.

| Kind | What it does | How it works |
| --- | --- | --- |
| Maker | Works one material into another form: burns, forges, grinds, grows | One material goes in and one comes out |
| Mixer | Joins two or more materials into one | The recipe and the ratio decide the result; units go in one by one, in any order |
| Stand | Changes a material that is put on it, by itself | It lays a condition that can be lost again, or turns the material into a new one for good ([Stands](#stands)) |
| Circle | Turns one material into another | Always at a loss: at least two units go in for one that comes out |

A work is one thing a station can make, and a job is one run of it. Every station is unlocked by its own research, and a station can learn a new work by a later research ([M_Research](../Progression/M_Research.md)). The stations, their kind and what each one makes: [_Prop_List › Stations of the Technology Tree](../../03_Entities/Props/_Prop_List.md#stations-of-the-technology-tree).

## Stands

A Stand changes a material that is put on it, by itself. It does one of two things. The one stand that wants hands is the Spirit Stand ([Stations That Work Alone](#stations-that-work-alone)).

### Stands That Lay a Condition

Four stands lay a condition. The material stays the same material, and the condition can be lost again ([M_Material_States › Conditions](../Inventory/M_Material_States.md#conditions)).

| Stand | Lays |
| --- | --- |
| Ember Stand | Hot |
| Sky Stand, by storm light | Charged |
| Frost Stand | Cold |
| Ward Stand | Sealed |

### Stands That Make a New Material

The other works of a stand turn a material into a new one for good: the Sky Stand by moonlight and by dawn light, the Shadow Stand, the Prism Stand, the Hourglass Stand and the Spirit Stand. What each one makes: [_Prop_List › Stations of the Technology Tree](../../03_Entities/Props/_Prop_List.md#stations-of-the-technology-tree).

### What a Stand Takes

A stand takes the materials the technology tree names for it, and refuses every other; that is room for alternate recipes ([_Item_List › Made Materials](../../03_Entities/Items/_Item_List.md#made-materials)). Three stands take more, and so does the Thaw Font, a Maker:

| Station | Also takes |
| --- | --- |
| Ember Stand | Every blade metal |
| Frost Stand | Every liquid, which freezes into a block |
| Ward Stand | Everything that would fade |
| Thaw Font | Any frozen liquid, sealed or not |

### The Open Sky

The rooms have no ceiling. The Sky Stand works by the light of the open sky: moon, storm and dawn. The dome of the Workshop Hall is open enough for it, so it stands in the hall as well as in a void room.

## Chains

A chain is the way of a material through several stations, from a raw to a part of a weapon.

### Recipes

A recipe names what goes in, what comes out and what is left over, in whole units ([M_Material_States › Units](../Inventory/M_Material_States.md#units)). A job takes one to three units, gives one unit and leaves at most one leftover. Every recipe: [_Item_List › Materials](../../03_Entities/Items/_Item_List.md#materials).

### One Work at a Time

- A station is set to one work. Where a station can make several things, a player chooses which, and the station keeps the choice. A team that wants two of them at once builds the station twice.
- A station takes only what its work needs, from hands, from a [pixie's](M_Material_Transport.md#pixies) wisps and from a [nixie's](M_Material_Transport.md#nixies) stream alike.
- If a player puts something on an empty station that only another of its works needs, the station switches to that work by itself. A wisp or a stream never switches it.

### Where a Chain Starts

Every chain starts with a raw. All but one come from the realms ([_Item_List › Raw Materials](../../03_Entities/Items/_Item_List.md#raw-materials)): carried home by players, sent through the Aether Chute, or sent by a rig ([M_Harvest_Rigs](../Exploration/M_Harvest_Rigs.md)).

## Buffers

A buffer is where units wait at a station for its next jobs. It is one of the station's inventories ([M_Inventory](../Inventory/M_Inventory.md#the-inventories)).

### The Input Buffer

Every input of a station has a buffer. It holds a few waiting units of each ingredient, beyond what the running job took. Hands, wisps and streams fill the same buffer.

### A Change of Work

A station that is set to another work empties its buffers. What the new work does not take comes out beside the station.

### Units That Can Set or Fade

- **A wisp or a stream does not send a unit that can set or fade into a buffer.** It takes the unit only when its job can start: as the last unit of that job, and only if nothing holds the job up.
- **A player may.** A unit put into a buffer by hand waits there, and its clock runs on.
- **Until then it waits on its output.** Where its clock runs meanwhile: [M_Material_States › Clocks](../Inventory/M_Material_States.md#clocks).
- **A unit that set or faded while it waited at a station,** so that the station does not take it any more, slides off and lies beside the station.

## Outputs

An output is where a station puts what it has made.

### Product and Tray

A station has up to two outputs. The product lies on one, and a station that leaves Slag or Taint has a leftover tray for it, a small tray beside the station. The next job starts only when the product of the last one has been taken.

### Slots

Each output has slots. A slot is a place for one pixie or nixie, so the slots of an output limit how many lines start there. Hands take from an output without a slot. How many slots: [Processing › Stations](../../06_Balancing/Processing.md#stations).

### Leftovers

- **Leftovers are not waste.** Some stations leave something over besides their product, and another station takes it ([_Item_List › Leftovers](../../03_Entities/Items/_Item_List.md#leftovers)).
- **Slag and Taint pile up on the leftover tray.** A full tray stops the station until somebody takes something off it. So a leftover is a line of its own to build, or a walk to the Void Bin.

### Smoke

Smoke never stops anything. It rises with every piece the station finishes and is gone, because the rooms have no ceiling, unless a Smoke Snare stands beside the station: the Snare catches it and gives Bound Smoke in a Jar.

## Fires

Some stations need a fire, and a fire has to be fed.

### Which Stations Burn

Which stations have a fire: [Processing › Stations](../../06_Balancing/Processing.md#stations), column "Fire burns".

- The Cinder Kiln and the Emberheart Forge feed their fire with what they work on anyway and never go out: the Kiln burns the wood it chars, and the Forge takes Charcoal in its recipe.
- The others have a hearth: they burn Charcoal on the side and stop without it.

### Feeding a Hearth

- **A hearth is fed like any station.** A player or a wisp brings Charcoal; one piece lasts for several jobs, and a hearth holds more than one. A new station comes with a lit hearth and its first piece.
- **Where Charcoal is also an ingredient,** as in the Mingling Crucible, the two are separate pieces. From a player's hands it goes into the recipe first, and into the fire when the recipe has its piece. A wisp feeds the fire first, so one line of Charcoal keeps both going.

### A Hearth That Runs Empty

A hearth that runs empty glows on for a while, and Charcoal that arrives in time catches by itself. After that the hearth is dark, and the station stands still until somebody brings an ember.

### Embers

- An ember is carried in an Ember Pot, by hand. It dies if the way is too long.
- The living coal of the Emberheart Forge never goes out, so there is always one place to take an ember from. Any other burning fire gives one as well.

## Hands and Helpers

A station is worked by a player, by an imp, or by nobody. A second player at a station speeds it up where the station allows it.

### Stations That Work Alone

Some stations start by themselves once everything lies on them and need nobody: every Circle, a few others, and every Stand but the Spirit Stand, which wants hands for a Core and for a modifier. The rest are pumped, struck, stirred, wound or blown, and stand still without hands. Which is which: [Processing › Stations](../../06_Balancing/Processing.md#stations).

### Imps

- **An imp works a station that wants hands.** It is a spirit bound into a Forged Head at the Spirit Stand. A player puts it onto a station, where it stays and works until somebody takes it off. A player can take the work over at any time.
- **An imp has one of three tiers,** written 1 to 3, as a pixie has. Imps of the same tier are merged into one imp of the next, at the Spirit Stand, and merging is not undone.
- **A higher tier works faster.** The first is clearly slower than a player, the third about as fast as one.
- **What an imp makes is always Standard,** whatever its tier. Only hands make a part better ([M_Processing_Mini_Game](M_Processing_Mini_Game.md)).
- **An imp does no carrying.** Pixies and nixies carry between stations ([M_Material_Transport](M_Material_Transport.md)).

## Components

A component is one of the two parts a weapon is joined from. There are five: the Blade and the Hilt of a sword, and the Core and the Short Shaft or Long Shaft of a wand or a staff.

### Where Components Are Made

The five components are made at three stations, like any material: the Rune Anvil, the Carving Spindle and the Spirit Stand. Which station makes which component, and from what: [_Item_List › Components](../../03_Entities/Items/_Item_List.md#components).

### Stocks

- **A component comes in several stocks,** and its station takes any of them. The stock is a property of the one material or component, not a material of its own: a Turned Shaft of Ebony is a Turned Shaft, works for the modifier Long like any other, and makes an Ebony Hilt.
- **A stock sets one constant of the weapon and nothing else:** Base Damage, or how long its treatments last ([M_Quality](../Crafting/M_Quality.md)).
- **A different substance makes a different component.** A treated metal such as Quenched or Hexed Steel makes a modifier, never a component.

### Where Every Chain Ends

A modifier's materials are worked into a component at the station that makes it ([M_Weapon_Modifiers](../Crafting/M_Weapon_Modifiers.md)). So the three component stations, which are among the first the team builds, stay the busiest in the workshop however far the tree has grown.

## Player Input

Load and unload: [M_Instant_Interaction](../Interaction/M_Instant_Interaction.md). Work: [M_Continuous_Interaction](../Interaction/M_Continuous_Interaction.md).

## Tunable Parameters

Values: [Processing › Stations](../../06_Balancing/Processing.md#stations) for durations, helpers, the input buffer, the output slots and the fuel, [Inventory › Clocks](../../06_Balancing/Inventory.md#clocks) for the ember.

| Parameter | Meaning |
| --- | --- |
| Duration | How long one job of a station takes, and how long working a modifier in takes |
| Max players | How many players can work a station together |
| Input buffer | How many units of one ingredient wait at a station |
| Leftover tray | How many leftovers fit beside a station |
| Output slots | How many pixies or nixies sit on a station's product, and how many on its leftover tray |
| Fuel | How many jobs a hearth does on one piece of Charcoal, and how long it glows on without one |
| Ember life | How long an ember lasts in an Ember Pot |
| Pace of an imp | How fast an imp of each tier works, compared with a player |
| Merging imps | How many imps of one tier make one of the next |

## Feedback

Each tier of an imp looks different. A stand shows the sign of its condition floating above it ([L00_Props › Stations of the Technology Tree](../../../Art_Direction/02_Locations/L00_Workshop/L00_Props.md#stations-of-the-technology-tree)).

## UI

- [UI_Interaction_Prompt](../../05_UI/Hud/UI_Interaction_Prompt.md): load, work, feed and light.
- [UI_Station_Output](../../05_UI/Screens/UI_Station_Output.md): choosing what a station makes.

## Dependencies

- Inputs from [M_Harvesting](../Exploration/M_Harvesting.md), mob drops ([_Mob_Roster](../../03_Entities/Mobs/_Mob_Roster.md)) and [M_Harvest_Rigs](../Exploration/M_Harvest_Rigs.md).
- [M_Material_States](../Inventory/M_Material_States.md): what a state and a condition ask of a chain.
- [M_Material_Transport](M_Material_Transport.md): how a material gets from one station to the next.
- [M_Material_Storage](../Inventory/M_Material_Storage.md): where a material waits between two stations.
- [M_Research](../Progression/M_Research.md): which stations and works the team has.
- [M_Processing_Mini_Game](M_Processing_Mini_Game.md): how hands make a part better than Standard.

## Used By

- [F02_Weapon_Crafting](../../01_Features/F02_Weapon_Crafting.md)

## Open Questions

- Keen, Slayer and Layered are made from metals that also make Blades. Cast Steel worked into a Cast Steel Blade is allowed for now; if it confuses, those three modifiers need other materials.
