# Build Plan: Factory, Then Combat

> Part of the [Development Roadmap](Development_Roadmap.md) · Design: [Changelog, 2026-12-27 and 2026-12-28](../GDD/00_Overview/Changelog.md) · Tech: [Technical Overview](../Technical_Design/Technical_Overview.md) · Build: [Implementation Status](Implementation_Status.md)

**Focus:** Bring the white-block build from three pipelines and an attack button to the technology tree and the horde, in two parts: factory first, combat second.

**Contents:** [How to Read This Plan](#how-to-read-this-plan) · [Overview](#overview) · [Part 1: Factory](#part-1-factory) · [Part 2: Combat](#part-2-combat) · [Left for Later](#left-for-later)

---

## How to Read This Plan

- **One step, one commit** in `armotheca_unity` (more if a step falls into clean halves). A step may break what a later step replaces, but only as its "Compiles, but" says.
- **Compiles** means: `unity recompile .` without errors for the game, the Editor and the test assemblies. A test of cut content is deleted or rewritten in the step that cuts the content, never left red or commented out.
- **The greybox is rebuilt** at the end of every step that changes data, prefabs or scenes, and `IA_Player.inputactions` is restored afterwards if its IDs changed.
- **Tests are written, not run,** unless the user asks. Say so in the commit.
- Every step is networked from the start ([Networking-First Principle](Development_Roadmap.md#networking-first-principle)).
- [Implementation Status](Implementation_Status.md) loses a row when a step closes the difference it names.
- **What a step needs and no spec says** is decided by the one who builds it, in the simplest form that plays, and written into the owner doc and the Changelog in the same step.

## Overview

| Step | Theme | Main output |
| --- | --- | --- |
| F1 | Table and data | `TechTree`, all definitions, items with conditions and a clock |
| F2 | Stations | 42 station prefabs that work by hand |
| F3 | Vessels and stores | States that have to be carried, set, fade and spill |
| F4 | Components and modifiers | Stocks, fitting, assembly, names |
| F5 | Floors and building | Pieces at runtime, the hall's floor, the building menu |
| F6 | Imps, tools, links, neighbours | Chains without hands |
| F7 | Research | Armoury, tree, gates, merchant, letters |
| F8 | Labs | Eight tier labs, first look at every chain |
| C1 | Slots and targets | Two slots, automatic plain attacks, no attack button |
| C2 | Modifier pipeline | Basic and Shape, hit rules, orbs with flights |
| C3 | Statuses and Actions | The other twelve modifiers |
| C4 | Horde | Minor Fauna as data, waves, new mobs |
| C5 | Arena | Racks, consoles, dummies, counters |
| C6 | Realm around it | Camera, forecast, treatment life, rigs, guardians |

---

## Part 1: Factory

Start with [Tech_Tree_Data](../Technical_Design/Processing/Tech_Tree_Data.md), then [_Processing_Module](../Technical_Design/Processing/_Processing_Module.md) and [_Automation_Module](../Technical_Design/Automation/_Automation_Module.md).

### F1: Table and Data

**Sources:** [Tech_Tree_Data](../Technical_Design/Processing/Tech_Tree_Data.md) · [_Core_Module › Items and Materials](../Technical_Design/Core/_Core_Module.md#items-and-materials) · [_Item_List](../GDD/03_Entities/Items/_Item_List.md) · [Processing balancing](../GDD/06_Balancing/Processing.md)

**Work:** `ItemValue`, `ItemPart`, `ModifierMark`, `MaterialRules`, `MaterialSettings`, `ItemRecord`; new `ItemDefinition` and `ItemCatalog`; `TechTree.cs` with every row; `GreyboxTree` for items, stocks, modifiers, recipes, stations, researches and texts; the new definition classes of Processing, Crafting and Progression; trees, extras and drops of the new raws in the realms' tables. Schema 2 of the save.

**Done when**
- The content tests of [Tech_Tree_Data](../Technical_Design/Processing/Tech_Tree_Data.md#testing-notes) are written and all assets are generated.
- **Compiles, but** the old stations still run on the old recipes, kept beside the new classes under their old names until F2.

### F2: Stations

**Sources:** [_Processing_Module › Stations](../Technical_Design/Processing/_Processing_Module.md#stations), [Work Steps](../Technical_Design/Processing/_Processing_Module.md#work-steps), [Fires](../Technical_Design/Processing/_Processing_Module.md#fires), [Station Visuals](../Technical_Design/Processing/_Processing_Module.md#station-visuals)

**Work:** `RecipeRules`, `ItemTray`, the new `Workstation`, unattended step, `LeftoverTray`, `Hearth`; `GreyboxStations` with models where they exist and white blocks where not; the five stations of Tier I in the hall; the output screen. Cut stations, recipes and unfinished component kinds go. The void room loses its line until F6.

**Done when**
- By hand, alone: Bog Oak and Iron Ore become a Blade and a Hilt, and the two a sword.
- A second player sees setting, units, progress and stall of every station, also after joining late.
- **Compiles, and the campaign can be played with swords.** Wands need F4.

### F3: Vessels and Stores

**Sources:** [_Interaction_Module › Vessels](../Technical_Design/Interaction/_Interaction_Module.md#vessels), [The Material Clock](../Technical_Design/Interaction/_Interaction_Module.md#the-material-clock), [Stores](../Technical_Design/Interaction/_Interaction_Module.md#stores)

**Work:** `MaterialClock` with its holders, vessels in `IItemPresenter`, the backpack rule, spilling, piles, `BurstService`, `Push`, the five stores as prefabs, clocks on labels and slots.

**Done when**
- Every row of [Processing › Clocks](../GDD/06_Balancing/Processing.md#clocks) but the two about neighbours (F6) can be seen running out in the hands, in a store and on the floor.
- A sprint with a Sack leaves a pile that another player sweeps up; dropped Blasting Powder throws both back.

### F4: Components and Modifiers

**Sources:** [_Crafting_Module](../Technical_Design/Crafting/_Crafting_Module.md) · [_UI_Module › Weapon Modifiers](../Technical_Design/UI/_UI_Module.md#weapon-modifiers)

**Work:** `StockDefinition`, `ModifierRules`, `TreatmentRules`, the new `AssembledWeapon` and `WeaponAssembler`, fitting recipes at the three component stations, the gauge for a Core, bench errors, names, the modifier widget, letters with the new criteria (`Element` from the treatment). The starter sword on Ironwood.

**Done when**
- Every one of the 24 modifiers can be worked into a component and into a finished weapon, and the third into one component is refused with a reason.
- The bench refuses two modifiers of one group. The backpack shows what a weapon carries.
- **Compiles, but** no modifier has an effect in a fight before C2.

### F5: Floors and Building

**Sources:** [_Automation_Module › Floors and Pieces](../Technical_Design/Automation/_Automation_Module.md#floors-and-pieces), [Building](../Technical_Design/Automation/_Automation_Module.md#building), [Saving](../Technical_Design/Automation/_Automation_Module.md#saving)

**Work:** pieces with numbers, spawned; `FloorDirectory`; the hall's floor; `StationBuilder` and `BuildPlan`; taking down; the building menu; saving of pieces, settings and stores; four void rooms with empty floors.

**Done when**
- A client builds a Bramble Vat, moves it, takes it down and has all materials back; the host sees the same.
- Hall and rooms look the same after leaving and continuing.

### F6: Imps, Tools, Links, Neighbours

**Sources:** [_Automation_Module › Stops](../Technical_Design/Automation/_Automation_Module.md#stops), [Imps](../Technical_Design/Automation/_Automation_Module.md#imps), [Links](../Technical_Design/Automation/_Automation_Module.md#links), [Neighbours](../Technical_Design/Automation/_Automation_Module.md#neighbours)

**Work:** the new `IItemStop`, `StopId`, imps with a state, `ToolSlot` in place of `RuneEngine`, `FloorLinks` with its view, `FloorNeighbours`, `SmokeDrift`, the supply hatch for all solids and vessels, links and routes in the save.

**Done when**
- In a void room, without a player: Iron Ore and Charcoal become Cast Steel through a Channel, and Brimstone becomes Blasting Powder through a Hopper.
- Two liquids in one Pipe give one tainted unit. A Rack of Charged Shards beside a Tank of Moonwater spoils it, and moving either saves it.

### F7: Research

**Sources:** [_Progression_Module](../Technical_Design/Progression/_Progression_Module.md) · [_UI_Module › Technology Tree](../Technical_Design/UI/_UI_Module.md#technology-tree) · [_Market_Module](../Technical_Design/Market/_Market_Module.md) · [_Orders_Module](../Technical_Design/Orders/_Orders_Module.md)

**Work:** `ResearchTree`, `ResearchManager`, `RecipeBook` with real answers, Armoury, lectern, racks, tree screen; gates in place of barriers; doors by open tier, void rooms with their conditions and imps; merchant goods; clients by reputation; the ritual without a tier. Workshop tiers and the ledger go. The development starts grant researches instead of tiers.

**Done when**
- From a new campaign: three swords research Forked and one more plain modifier, a sword with Forked opens Tier III, and the door to L02 is for sale.
- The Spirit Stand opens the tower and the first void room with two imps.
- **Compiles, and the campaign can be played** to the end of the tree; fights are still the old ones.

### F8: Labs

**Sources:** [Test_Labs](../Technical_Design/Automation/Test_Labs.md)

**Work:** `SessionRoot`, session scenes in `NetworkSettings`, `LabPlanner`, `GreyboxLabs`, supply, sink, samples, menu, `-lab`.

**Done when**
- Each of the eight entries of **Armotheca › Labs** opens a scene in which every station of the tier stands in its chain, and in Play all sinks fill.
- Whatever a lab shows to be wrong with a duration, a clock or a way is corrected in the balancing sheet and in the table.

---

## Part 2: Combat

Start with [_Combat_Module](../Technical_Design/Combat/_Combat_Module.md), then [Horde](../Technical_Design/Exploration/Horde.md). The factory part has to be done up to F4; F8 is needed for C5.

### C1: Slots and Targets

**Sources:** [_Combat_Module › Targets](../Technical_Design/Combat/_Combat_Module.md#targets), [Automatic Attacks](../Technical_Design/Combat/_Combat_Module.md#automatic-attacks) · [_Interaction_Module › Player Components](../Technical_Design/Interaction/_Interaction_Module.md#player-components)

**Work:** two weapon slots and their HUD; `TargetField`, `CreatureTarget` on the build's mobs and guardians; `PlayerCombat` with two `SlotAttack`s; plain sword, wand and staff; attack button, chain and aim assist go; the training dummy leaves the hall.

**Done when**
- In a realm both weapons attack by themselves, in the workshop none does, and a client's weapons kill on the host.
- **Compiles, and the old mobs can be fought** with the new attacks.

### C2: Modifier Pipeline

**Sources:** [_Combat_Module › Modifier Pipeline](../Technical_Design/Combat/_Combat_Module.md#modifier-pipeline), [Hit Resolution](../Technical_Design/Combat/_Combat_Module.md#hit-resolution), [Orb System](../Technical_Design/Combat/_Combat_Module.md#orb-system)

**Work:** `AttackModifierDefinition` from the table, `AttackCompiler`, `HitRules`, `HitResolver`; armour and size in the mob data; the three forms for swords; the four flights of orbs.

**Done when:** the twelve Basic and Shape modifiers do on all three weapon types what [Combat › Weapon Modifiers](../GDD/06_Balancing/Combat.md#weapon-modifiers) says, and look the same on two peers.

### C3: Statuses and Actions

**Sources:** [_Combat_Module › Statuses](../Technical_Design/Combat/_Combat_Module.md#statuses), [Hit Resolution](../Technical_Design/Combat/_Combat_Module.md#hit-resolution)

**Work:** `StatusBoard`, the burn loop, six Actions, the queue of late hits, marks on targets.

**Done when:** a weapon with four modifiers works as the sum of its parts, and no Action starts another.

### C4: Horde

**Sources:** [Horde](../Technical_Design/Exploration/Horde.md) · [Mob_AI](../Technical_Design/Exploration/Mob_AI.md)

**Work:** `RealmGrid` from the generator, `FlowField`, `HordeSystem`, behaviours, snapshots, lives, hits, `HordeView`; `WaveDirector` and `PressureSettings`; mites, shellbacks and spitters in their skins; touch damage; Bramble Stalker and Void Slime move over. `ForecastState`, `ForecastRules` and `DoorForecast`, still without its panel.

**Done when**
- 150 mobs close in on two players in two processes; both see the same number, and frame time and traffic are written into [Horde](../Technical_Design/Exploration/Horde.md#testing-notes).
- All four realms have waves.

### C5: Arena

**Sources:** [Test_Labs › The Combat Arena](../Technical_Design/Automation/Test_Labs.md#the-combat-arena)

**Work:** `Lab_Arena`, `Realm_Arena`, racks, consoles, dummies, counters.

**Done when:** every modifier can be tried on every enemy within ten seconds of pressing Play. The numbers of the balancing sheet are gone through once here and corrected.

### C6: The Realm Around It

**Sources:** [_Movement_Module › Cameras](../Technical_Design/Movement/_Movement_Module.md#cameras) · [Horde › Forecast](../Technical_Design/Exploration/Horde.md#forecast) · [Door_Instances › Counting Treatments](../Technical_Design/Exploration/Door_Instances.md#counting-treatments) · [Resource_Nodes › Harvest Rigs](../Technical_Design/Exploration/Resource_Nodes.md#harvest-rigs)

**Work:** the realm camera with fading; the forecast's panel on the doors, its turning and its save; treatment life; rigs, baskets, HUD arrow; guardians with armour and statuses; the performance probe at the new caps.

**Done when**
- A treatment on Ironwood is gone on the third expedition; a hardened one is seen to do less.
- A rig on an Iron Vein fills the basket until the horde breaks it.
- **The campaign can be played** from the first letter to the Uber-Weapon with the new rules.

---

## Left for Later

- **The merged stations.** On 2026-12-29 the design went from 42 stations to 31, with eight new works that are researches of their own ([_Prop_List](../GDD/03_Entities/Props/_Prop_List.md#stations-of-the-technology-tree), [M_Research](../GDD/02_Systems/Progression/M_Research.md#rules)). Everything built by this plan still has the 42. To follow: `TechTree.cs` and the generator, the research kind for a work, a recipe's own time, the Crucible's fire, the lab scenes, texts and content tests ([Tech_Tree_Data](../Technical_Design/Processing/Tech_Tree_Data.md)).
- Final models and looks: stations are being made beside this plan; the new mobs have no look yet ([_Mob_Roster › Gaps](../GDD/03_Entities/Mobs/_Mob_Roster.md#gaps)).
- The Rune Lift, the drifting tip of the horn, alternate recipes, blueprints.
- Sound for the stations and the 24 modifiers beyond placeholders.
- A playtest by people. Every number in these systems is a first guess.
