---
id: M_Inventory
type: mechanic
system: Inventory
status: Draft
---

# Inventory (Where Every Item Is)

> **System:** [_Inventory_System](_Inventory_System.md) · **Technical:** [_Inventory_Module](../../../Technical_Design/Inventory/_Inventory_Module.md)

## Summary

Every item is somewhere: in a player's hands, in a station, in a store, on its way through the air or on the floor. Each of these places is an inventory, and all inventories follow the same few rules.

**Contents:** [Items](#items) · [Inventories](#inventories) · [The Floor](#the-floor) · [Moving an Item](#moving-an-item) · [When an Inventory Goes Away](#when-an-inventory-goes-away)

## Items

### What an Item Is

An item is anything a player can hold ([_Item_List](../../03_Entities/Items/_Item_List.md)):

- a unit of a material: a raw, a made material or a leftover ([M_Material_States › Units](M_Material_States.md#units));
- a component or a weapon;
- a helper: an imp, a pixie or a nixie;
- a letter or a catalyst.

### One Place at a Time

Every item is in exactly one inventory at any moment. It is never in two, and never nowhere.

## Inventories

### What an Inventory Is

An inventory is a place that holds items. It has one slot or several. A slot holds one item, or, where the inventory counts units, several units of one material. Each inventory takes only certain items.

### Why One Model

- **A player always knows where a thing is.** Nothing vanishes into a machine: what a station holds lies on it, and what a line carries is seen in the air.
- **A rule learned once holds everywhere.** A full inventory takes nothing more, a clock runs or does not run by the place, and what an inventory held is never lost when the inventory goes.

### The Inventories

| Inventory | Belongs to | Holds | Does a clock run there? | Rules |
| --- | --- | --- | --- | --- |
| Hands | A player | One item of any kind; what is not a solid, in its vessel | Yes | [M_Carry_Model](M_Carry_Model.md) |
| Weapon slots | A player | One sword, and one wand or staff | Weapons have no clock | [M_Carry_Model](M_Carry_Model.md) |
| Backpack | A player | Solid items, one in each slot | Yes | [M_Carry_Model](M_Carry_Model.md) |
| Input buffer | A station | A few units of each ingredient of its work | Yes | [M_Resource_Processing › Buffers](../Processing/M_Resource_Processing.md#buffers) |
| The job | A station | The units the running job took | No: it has stopped for good | [M_Material_States › Clocks](M_Material_States.md#clocks) |
| Product output | A station | The product of its last job | No, on the station that made it | [M_Resource_Processing › Outputs](../Processing/M_Resource_Processing.md#outputs) |
| Leftover tray | A station that leaves Slag or Taint | Units of its leftover | Leftovers have no clock | [M_Resource_Processing › Leftovers](../Processing/M_Resource_Processing.md#leftovers) |
| Hearth | A station with a fire | Pieces of Charcoal | Charcoal has no clock | [M_Resource_Processing › Fires](../Processing/M_Resource_Processing.md#fires) |
| Helper places | A station or a store | An imp on the station; a pixie or a nixie in each slot of an output | Helpers have no clock | [M_Resource_Processing › Imps](../Processing/M_Resource_Processing.md#imps), [Slots](../Processing/M_Resource_Processing.md#slots) |
| Store | The team's floor | Units of one material | Fading goes on; setting does not | [M_Material_Storage](M_Material_Storage.md) |
| Wisp | A pixie's line | One unit, while it flies | Yes | [M_Material_Transport › Wisps](../Processing/M_Material_Transport.md#wisps) |
| Stream | A nixie's line | The unit that is pouring | No | [M_Material_Transport › The Stream](../Processing/M_Material_Transport.md#the-stream) |
| Floor | A room: the hall, a void room or a realm | Every item that lies loose | Yes, as in the hands | [The Floor](#the-floor) |

Other props hold items too, for example the Assembly Bench, the Weapon Rack and the receiving baskets beside the doors ([_Prop_List](../../03_Entities/Props/_Prop_List.md)). They are inventories as well, and what each one takes is told with the prop.

## The Floor

The floor of a room holds every item that lies loose in it: a drop from a node or a mob, a unit that came out beside a station, something a player put down or lost.

- **A unit on the floor is in its container or vessel,** and its clock runs there as it does in the hands ([M_Material_States › Clocks](M_Material_States.md#clocks)).
- **Only hands take from the floor.** No pixie and no nixie does. A player picks an item up into the hands, and a drop from a node or a mob goes into the backpack of a player who walks over it ([M_Carry_Model](M_Carry_Model.md)).
- **Two things do not last on the floor:** Blasting Powder that is dropped bursts, and a frozen block that thaws there is lost. Spilled powder lies as a pile until somebody sweeps it up ([M_Material_States › Mishaps](M_Material_States.md#mishaps)).

## Moving an Item

### Who Moves an Item

- **A player,** by hand: taking, putting down, handing over ([M_Instant_Interaction](../Interaction/M_Instant_Interaction.md)).
- **A station,** when a job takes its units from the buffer and puts its product on the output.
- **A pixie or a nixie,** from the output it sits on to its target ([M_Material_Transport](../Processing/M_Material_Transport.md)).

### When a Move Happens

- **An item moves whole,** from one inventory to another. There is no half of an item on the way.
- **A move needs a target that takes the item and has room for it.** A wisp and a stream hold that room from the moment they start.
- **Where there is no room, the item stays where it is.** Nothing is lost because something was full: a station waits, a line waits, a drop stays on the floor.

### Between Rooms

A line never leaves its room. Between rooms an item goes by hand, through the Aether Chute from a realm, or through the supply hatch of a void room ([M_Carry_Model](M_Carry_Model.md#rules)).

### Where an Item Ends

An item leaves the game when a job uses it up, when a weapon is delivered, when the Void Bin destroys it, or by a mishap ([M_Material_States › Mishaps](M_Material_States.md#mishaps)).

## When an Inventory Goes Away

What an inventory held is not lost with it. The items go to the floor beside where it was, or travel with it.

| What happens | Where its items go |
| --- | --- |
| A station is taken down | Everything on it drops beside it: its leftover tray, its imp, its pixies and nixies ([M_Station_Building](../Processing/M_Station_Building.md#edge-cases)) |
| A station is moved | Its leftover tray and its helpers are carried along; nothing else may lie on it ([M_Station_Building › What Can Be Lifted](../Processing/M_Station_Building.md#what-can-be-lifted)) |
| A store is moved | It is lifted with everything in it |
| A station is set to another work | What the new work does not take comes out beside the station ([M_Resource_Processing › A Change of Work](../Processing/M_Resource_Processing.md#a-change-of-work)) |
| The target of a wisp or a stream is gone | The unit is put down beside the place it was sent to ([M_Material_Transport](../Processing/M_Material_Transport.md#edge-cases)) |
| A player leaves the session | Hands, backpack and weapon slots drop where the player stood ([M_Carry_Model](M_Carry_Model.md#rules)) |
| A player bleeds out | [M_Health_And_Downed](../Combat/M_Health_And_Downed.md) |

## Player Input

A player moves items with the interact button and the backpack screen ([M_Carry_Model › Player Input](M_Carry_Model.md#player-input), [M_Instant_Interaction](../Interaction/M_Instant_Interaction.md)).

## Tunable Parameters

Values: [Inventory › Carry Model](../../06_Balancing/Inventory.md#carry-model) and [Inventory › Storage](../../06_Balancing/Inventory.md#storage); a station's buffers, tray and slots in [Processing › Stations](../../06_Balancing/Processing.md#stations).

| Parameter | Meaning |
| --- | --- |
| Size | How many slots, or how many units, each inventory holds |

## Edge Cases

- **Two players reach for the same item at the same moment:** one gets it, and the other's hands stay as they were.

## UI

- [UI_Backpack](../../05_UI/Screens/UI_Backpack.md), [UI_Weapon_Slots](../../05_UI/Hud/UI_Weapon_Slots.md), [UI_Interaction_Prompt](../../05_UI/Hud/UI_Interaction_Prompt.md)

## Dependencies

- [M_Material_States](M_Material_States.md): what a unit is, and the clock that runs or stops by the place.
- [M_Carry_Model](M_Carry_Model.md): the inventories of a player.
- [M_Material_Storage](M_Material_Storage.md): the stores.
- [M_Resource_Processing](../Processing/M_Resource_Processing.md): the inventories of a station.
- [M_Material_Transport](../Processing/M_Material_Transport.md): the wisps and streams that move a unit between two inventories.
- [M_Station_Building](../Processing/M_Station_Building.md): what happens to a station's items when it is moved or taken down.

## Used By

- [F02_Weapon_Crafting](../../01_Features/F02_Weapon_Crafting.md), [F03_Expeditions](../../01_Features/F03_Expeditions.md)

## Open Questions

- A store that is taken down while it holds units: do they drop to the floor, or is it refused until the store is empty?
- The Assembly Bench, the Weapon Rack and the receiving baskets are inventories by these rules, but their docs do not say what each takes in these words yet.
