---
id: M_Material_Processing
type: mechanic
system: Processing
status: Draft
---

# Material Processing (Stations and Chains)

> **System:** [_Processing_System](_Processing_System.md) · **Technical:** [_Processing_Module › Stations](../../../Technical_Design/Processing/_Processing_Module.md#stations), [Jobs](../../../Technical_Design/Processing/_Processing_Module.md#jobs), [Fires](../../../Technical_Design/Processing/_Processing_Module.md#fires)

## Summary

Raw materials pass through chains of stations and become the materials that weapons are made from. Each station does one kind of thing to a material. Some need hands, and some need a fire that has to be fed. Old materials keep going into new ones.

**Contents:** [Station Kinds](#station-kinds) · [Stands](#stands) · [Works](#works) · [What a Station Holds](#what-a-station-holds) · [A Job](#a-job) · [Outputs](#outputs) · [Fires](#fires) · [Components](#components) · [Using a Station](#using-a-station)

## Station Kinds

A station takes units of material, does one thing to them and gives a product. Every station is one of four kinds. A kind always works the same way, so a new station is understood at first sight.

| Kind | What it does | How it works |
| --- | --- | --- |
| Maker | Works one material into another form: burns, forges, grinds, casts | One material goes in and one comes out; a few need a second one beside it, such as the charcoal of a smelted ore |
| Mixer | Joins two or more materials into one | The recipe and the ratio decide the result; units go in one by one, in any order |
| Stand | Changes a material that is put on it, by itself | It lays a condition that can be lost again, or turns the material into a new one for good ([Stands](#stands)) |
| Circle | Turns one material into another | Always at a loss: at least two units go in for one that comes out |

The stations, their kind and what each one makes: [_Prop_List › Stations](../../03_Entities/Props/_Prop_List.md#stations).

## Stands

- **A Stand lays a condition.** The material stays the same material, and the condition can be lost again ([M_Item_Conditions › Material Conditions](../Inventory/M_Item_Conditions.md#material-conditions)).
- **Or it makes something new** for good, like any other station. The Spirit Stand wants hands for it.

### Which Stand Lays What

| Stand | Lays |
| --- | --- |
| Ember Stand | Hot |
| Sky Stand, by storm light | Charged |
| Frost Stand | Cold |
| Ward Stand | Sealed |

### What a Stand Takes

Most stands take only the materials their recipes name. Three stands take more, and so does the Thaw Font, which is a Maker:

| Station | Also takes |
| --- | --- |
| Ember Stand | Every blade metal ([_Item_List](../../03_Entities/Items/_Item_List.md#blade-metals)) |
| Frost Stand | Every liquid, which freezes into a block |
| Ward Stand | Everything that would fade |
| Thaw Font | Any frozen liquid, sealed or not |

What a stand that lays a condition refuses: [M_Item_Conditions › One Fading Condition](../Inventory/M_Item_Conditions.md#one-fading-condition).

### The Open Sky

The rooms have no ceiling. The Sky Stand works by the light of the open sky: moon, storm and dawn. The dome of the Workshop Hall is open enough for it, so it stands in the hall as well as in a void room.

## Works

A work is one thing a station can make. A chain is the way of a material through several works, from a raw to a part of a weapon.

### Recipes

A recipe says what a work does: what goes in, what comes out and what is left over, in whole units ([M_Item › Units](../Inventory/M_Item.md#units)). A job takes one to three units, gives one unit and leaves at most one leftover. Every recipe: [_Item_List › Materials](../../03_Entities/Items/_Item_List.md#materials) and [Components](../../03_Entities/Items/_Item_List.md#components).

- **An ingredient can be a choice** of several materials: a Turned Shaft is made of any of the four timbers.
- **A recipe takes a material under exactly the conditions it names,** and under no others. Sealed never gets in the way: a sealed unit is taken like one without a seal.

### One Work at a Time

- **A station is set to one work,** and it takes only what that work needs. Where a station has several, a player chooses which, and the station keeps the choice. A team that wants two of them at once needs the station twice.
- **An empty station follows what a player gives it.** Where the backpack has nothing for the work it is set to, but something that another of its works needs, the press gives that and sets the station to that work.
- **The work can be changed until a job has begun.** What the new work does not take comes out beside the station and lies on the floor ([M_Inventory › The Scene Inventory](../Inventory/M_Inventory.md#the-scene-inventory)).

### Softening a Lump

A lump goes back to the station that made the paste or the metal ([M_Item_Conditions › Mishaps](../Inventory/M_Item_Conditions.md#mishaps)). Making it soft again is a work of that station like any other: one lump goes in, one unit of the soft material comes out, and it takes less time than making a new one.

## What a Station Holds

A station has up to three inventories ([M_Inventory › Inventories](../Inventory/M_Inventory.md#inventories)), and beside it a leftover tray, if one of its works leaves something that has to be taken away.

| Inventory | Slots | Item filter | Clocks | Who puts in and who takes out |
| --- | --- | --- | --- | --- |
| Input | One for each ingredient of the work | In each slot its own ingredient | Run | Players put in; the station uses units up |
| Output | One | The product | Held up, every one | The station puts in; players take out |
| Fuel, only with a hearth | One for Charcoal, one for an ember | Charcoal; an ember while the hearth is dark | None to run | Players put in; the fire uses units up |

- **Every slot holds one stack** ([M_Item › Stacks](../Inventory/M_Item.md#stacks)). So one ingredient never takes the room of another, and a station can be loaded for many jobs at once.
- **A unit in the input is not taken back** with a press. It comes out only when the station is set to a work that does not take it.
- **A unit that sets or fades in the input,** so that the work does not take it any more, slides off and lies on the floor beside the station ([M_Item_Conditions › What Leaves Its Place](../Inventory/M_Item_Conditions.md#what-leaves-its-place)).

## A Job

A job is one run of a work. The making of a component is a job in several strikes ([M_Processing_Mini_Game](M_Processing_Mini_Game.md)).

- **A job can begin** when all units of its recipe lie in the input, the output and the leftover tray have room for what it gives, and the fire burns, if the station has one.
- **As it begins it uses its units up.** From then on nothing in it sets or fades, however long it takes, and the work cannot be changed until it is done.
- **When it is done,** the product lies in the output and the leftover on its tray.

### Alone or by Hand

- **A station that works alone** begins each job by itself, one after the other, for as long as it can.
- **A station that wants hands** is pumped, struck, stirred or turned: a player holds, and the job begins with the hold ([M_Continuous_Interaction](../Interaction/M_Continuous_Interaction.md)). Whoever goes on holding goes on with the next job, until none can begin. Work that was let go is not lost: the units stay in the job.
- **A second player speeds the work up** where the station allows it.

Which is which, how long a job takes and how many players can work it: [Processing › Stations](../../06_Balancing/Processing.md#stations).

## Outputs

### Product

- **The products of a station lie in a stack** in its output, and it works on until that stack is full or another product still lies there.
- **No clock runs on the output.** The clock of a Hot ingot, a paste or a molten metal starts when it is taken away from there ([M_Item_Conditions › When the Clock Runs](../Inventory/M_Item_Conditions.md#when-the-clock-runs)).

### Leftovers

Leftovers are not waste: another station takes them ([_Item_List › Leftovers](../../03_Entities/Items/_Item_List.md#leftovers)).

- **Slag and Taint pile up on the leftover tray,** a small tray beside the station and a target of its own. It holds one stack: a press takes a unit, the options button the whole stack, and only the station puts something on it.
- **A full tray stops the station** until somebody takes something off it.
- **Smoke never stops anything.** It rises with every piece the station finishes and is gone through the open roof ([The Open Sky](#the-open-sky)).

## Fires

Some stations need a fire. Which fire each has: [Processing › Stations](../../06_Balancing/Processing.md#stations).

| Fire | How it burns | Example |
| --- | --- | --- |
| Own | It burns what the station works on, for as long as a job runs | Cinder Kiln |
| Living coal | It never goes out | Emberheart Forge |
| Hearth | It burns Charcoal on the side, and without it the station stands still | Ember Stand |

### Feeding a Hearth

- **A piece of Charcoal lasts for several jobs.** The hearth takes the next one out of the fuel when it needs it. A station that stands idle burns nothing.
- **A new station comes with a lit hearth** and its first piece.
- **Where Charcoal is also an ingredient,** as in the Mingling Crucible, a unit that is given goes where fewer lie. So one stack of Charcoal keeps both going.

### A Hearth That Runs Empty

A hearth that runs empty glows on for a while, and Charcoal that arrives in time catches by itself. After that the hearth is dark. It still takes Charcoal, but the station stands still until somebody brings an ember.

### Embers

- **An ember is taken from any fire that burns** ([M_Item › Flame](../Inventory/M_Item.md#flame)), and it does not weaken the fire. The living coal of the Emberheart Forge never goes out, so there is always one place to take an ember from.
- **It is carried in an Ember Pot** and dies if the way is too long.
- **It is used up as it is put into a dark hearth,** which then glows as one does that has just run empty: Charcoal that lies there or arrives in time catches.

## Components

The five components of the weapons are made at three stations like any material ([_Item_List › Components](../../03_Entities/Items/_Item_List.md#components)). What is different about them:

- **A component keeps what it was made from** as its stock, and so does a Turned Shaft ([M_Quality › Stocks](../Crafting/M_Quality.md#stocks)).
- **It has a Quality,** set by the strikes of the player who makes it ([M_Processing_Mini_Game](M_Processing_Mini_Game.md)).
- **Components do not stack,** so the one in the output has to be taken before the next can be made ([Product](#product)).
- **The same station works modifiers into it,** which is one more work of the station ([M_Weapon_Modifiers › Working One In](../Crafting/M_Weapon_Modifiers.md#working-one-in)).

## Using a Station

What each input does, by the rule for every target ([M_Targeting › The Three Inputs](../Interaction/M_Targeting.md#the-three-inputs)):

| Input | At a station that wants hands | At a station that works alone |
| --- | --- | --- |
| Press interact | Takes one unit of the product. Where none lies, gives the first unit of the backpack that the station takes: an ingredient, Charcoal, an ember | The same |
| Hold interact | Works the station | Loads it: gives everything the station takes and has room for |
| Options button | Take the whole product stack; load everything; open the window; choose the work; take an ember from the burning fire | The same, without loading and without a window |

- **An option is offered only while it can be done,** and several are chosen from a list ([M_Targeting › Several Options](../Interaction/M_Targeting.md#several-options)).
- **Loading takes** as much of every stack as fits.
- **The stations that make components have a window** ([UI_Station_Window](../../05_UI/Screens/UI_Station_Window.md)). A press gives the first unit that fits; in the window a player picks which one goes in, and takes back what is not used up yet. At other stations one unit is as good as the next, so they have none.
- **The assembly bench** is used the same way, but its options button opens its window at once ([M_Assembly › Using the Bench](../Crafting/M_Assembly.md#using-the-bench)).

## Tunable Parameters

Values: [Processing › Stations](../../06_Balancing/Processing.md#stations), [Lumps](../../06_Balancing/Processing.md#lumps) and [Fires](../../06_Balancing/Processing.md#fires); the clock of an ember: [Inventory › Clocks](../../06_Balancing/Inventory.md#clocks); how long loading takes: [Inventory › Storage](../../06_Balancing/Inventory.md#storage).

| Parameter | Meaning |
| --- | --- |
| Duration | How long one job of a work takes |
| Max players | How many players can work a station together |
| Jobs per piece of Charcoal | How many jobs a hearth does on one piece |
| Glow | How long a hearth glows on without Charcoal |

## Feedback

- **What lies in a station is seen on it:** one unit of each stack, the ingredients on one side, the product on the other, the Charcoal at the hearth, the leftover on its tray.
- **Above every station stands what it makes,** how far the job is, or why it stands still ([UI_Station_Marker](../../05_UI/World/UI_Station_Marker.md)).

## UI

- [UI_Interaction_Prompt](../../05_UI/Hud/UI_Interaction_Prompt.md): what the three inputs do, and why one cannot be done.
- [UI_Options](../../05_UI/Screens/UI_Options.md): choosing the work, with what goes into each.
- [UI_Station_Marker](../../05_UI/World/UI_Station_Marker.md): what a station does, from afar.

## Dependencies

- [M_Item](../Inventory/M_Item.md): the units a recipe counts in, and the state of each.
- [M_Item_Conditions](../Inventory/M_Item_Conditions.md): what a condition and a clock ask of a chain.
- [M_Inventory](../Inventory/M_Inventory.md): the rules the inventories of a station follow, and the scene inventory that takes what comes out beside it.
- [M_Inventory_Player](../Inventory/M_Inventory_Player.md): the backpack a player loads from and unloads into.
- [M_Targeting](../Interaction/M_Targeting.md) and [M_Continuous_Interaction](../Interaction/M_Continuous_Interaction.md): the inputs, and the hold that works.
- [M_Material_Storage](../Inventory/M_Material_Storage.md): where a material waits between two stations.
- [M_Processing_Mini_Game](M_Processing_Mini_Game.md): the strikes a component is made in.

## Used By

- [F02_Weapon_Crafting](../../01_Features/F02_Weapon_Crafting.md)
- [M_Assembly](../Crafting/M_Assembly.md), [M_Weapon_Modifiers](../Crafting/M_Weapon_Modifiers.md): the bench is used like a station, and a modifier is a work of one.
- [F07_Co_Op](../../01_Features/F07_Co_Op.md)

## Waits for Later Steps

What the design of stations holds on `master` and this branch does not have yet ([Rebuild_Plan](../../../Development_Phases/Rebuild_Plan.md#the-order)). Until stations are built by the team, one of each of the first ones stands in the workshop.

- **The other stations.** Those that are not in the game yet are marked in [_Prop_List › Stations](../../03_Entities/Props/_Prop_List.md#stations).
- **Stations as something that is built:** their price, the grid, moving and taking them down, and what becomes of the units in them then. With Building.
- **Neighbours,** which the grid decides: Blasting Powder beside a lit fire bursts after a few seconds, and moving either of the two away in time saves it; a Smoke Snare beside a station catches its Smoke. With Building.
- **Helpers:** the imp that works a station that wants hands, set and taken off with the options; the perches on the outputs, where pixies and nixies sit; what a line brings and when. A line never sets a station to another work, and it does not send a unit whose clock would run in the input until the job can begin. With Transport.
- **Which stations and works the team has:** with Research, in Progression.
- **Where the raws come from:** with Exploration. Until then they lie in the workshop as test content.
- **Saving what lies in a station,** its work and its fire: with the step that brings saving back.

## Open Questions

- Play decides whether Blasting Powder beside a fire is a puzzle or a nuisance.
