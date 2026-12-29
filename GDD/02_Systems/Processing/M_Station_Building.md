---
id: M_Station_Building
type: mechanic
system: Processing
status: Draft
---

# Station Building

> **System:** [_Processing_System](_Processing_System.md) · **Technical:** [_Automation_Module › Building](../../../Technical_Design/Automation/_Automation_Module.md#building)

## Summary

The team builds the stations it has researched, as many as it wants, and arranges them on a grid in the Workshop Hall and in its void rooms ([L00_Workshop](../../04_Locations/L00_Workshop/L00_Workshop.md)).

**Contents:** [Building](#building) · [The Grid](#the-grid) · [Moving and Taking Down](#moving-and-taking-down)

## Building

Building is how a researched station gets onto the floor. The team decides how many of each it wants and where they stand.

### What Can Be Built

- **Every researched station,** from the building menu ([M_Research](../Progression/M_Research.md), [UI_Building_Menu](../../05_UI/Screens/UI_Building_Menu.md)).
- **The same station again,** as often as the team wants. A second Rune Anvil is the answer to a bottleneck and needs no second research.
- **Stores,** from the same menu. Which station brings them: [M_Material_Storage › Stores](M_Material_Storage.md#stores).

### What Is Not Built

Imps, pixies and nixies are not built. They are made at the Spirit Stand ([M_Material_Processing › Hands and Helpers](M_Material_Processing.md#hands-and-helpers), [M_Material_Transport › Pixies](M_Material_Transport.md#pixies)).

### What Building Costs

- **A station costs raw materials only,** taken from the workshop's shelves. Gold buys no stations.
- **A station costs the raws that are new when it is researched,** alone or beside older ones, so building it is the first use of a new realm. Where the tree brings no new raw, a station costs older ones.
- **Stores cost nothing.**

### Where Stations Stand

Two kinds of floor take stations: the building floor of the Workshop Hall, around the Assembly Bench, and the floor of every void room. All stations may stand on either. Pixies and nixies work on both, but a line never leaves its room ([M_Material_Transport › Lines](M_Material_Transport.md#lines)).

### The Start of a Campaign

The first stations and the Assembly Bench stand in the hall from the start ([M_Research](../Progression/M_Research.md#rules)).

## The Grid

A building floor is a grid of square cells. A station or a store covers a few of them, and larger stations cover more. The grid decides where a station fits, what stands beside what, and where a line can go.

### Placing

A player chooses a station in the menu, sees it in front of them on the grid, turns it by quarters and sets it down. The cost is paid at that moment, and the station stands at once.

### Where a Place Is Allowed

A place is allowed only if all of this is true:

- Every cell the object would cover is on the floor and free.
- The cell in front of it, where a player stands to use it, is free, and the object covers no such cell of another one.
- It does not stand on a player or on cells that are kept free: the entrance of a void room, and in the hall the ring around the Assembly Bench and the lanes between the hall's exits.
- It cuts nothing off: every object and every player can still be reached.

### Neighbours

Neighbours are objects whose cells share an edge. What a fire does to a neighbour: [M_Material_Processing › Blasting Powder Beside a Fire](M_Material_Processing.md#blasting-powder-beside-a-fire).

## Moving and Taking Down

Trying a layout never costs anything but time.

### Lifting and Taking Down

- A station can be lifted and set down elsewhere on its floor, for free. Until then it follows the player as a preview on the grid; it is not an item.
- A station that has been lifted can be taken down instead of set down, and that gives its full cost back.

### What Can Be Lifted

- **Only an empty station can be lifted.** It cannot be lifted while a product lies on it, while a unit is in its input slots ([M_Material_Processing › Buffers](M_Material_Processing.md#buffers)) or while something is in the air on its way to it.
- **Its leftover tray, its hearth and its helpers do not hold it.** What lies on the tray is carried along, and so is the Charcoal in the hearth, and an imp, a pixie or a nixie that sits on the station. A line that no longer fits where the station is set down stops ([M_Material_Transport › A Line That Stops](M_Material_Transport.md#a-line-that-stops)).
- **A store is lifted with everything in it,** and keeps the units of its storage inventory ([M_Material_Storage › What a Store Holds](M_Material_Storage.md#what-a-store-holds)).
- **The Assembly Bench of the hall cannot be moved.**

## Player Input

| Key | Gamepad | Action |
| --- | --- | --- |
| `B` | D-pad up | Open the building menu |
| Interact | — | Set the station down |
| `R` | Right shoulder | Turn it by a quarter |
| Options button | Options button | Put it back: nothing is built, nothing is paid |
| `B`, while moving something that stood already | D-pad up | Take it down for its full cost |

An object that already stands is lifted by a hold at the grip on its front corner.

## Tunable Parameters

Values: [Processing › Station Building](../../06_Balancing/Processing.md#station-building)

| Parameter | Meaning |
| --- | --- |
| Materials | Which raws a station costs, and how many |
| Cell size | How long one side of a cell is |
| Grid size | How many cells the floor of the hall and of a void room has |
| Kept free | How wide the ring around the Assembly Bench and the lanes of the hall are |
| Footprint | How many cells a station or a store covers |

## Edge Cases

- **The last materials are used by somebody else while a player looks for a place:** nothing is built, and the player sees what is missing.
- **A station is taken down:** an imp, a pixie or a nixie that sat on it is a unit again and drops beside it, and so does whatever lies on its leftover tray and in its hearth ([M_Inventory › The Scene Inventory](../Inventory/M_Inventory.md#the-scene-inventory)).
- **Something is moved or built so that a line loses a place it needs:** [M_Material_Transport › A Line That Stops](M_Material_Transport.md#a-line-that-stops).

## Feedback

The player sees beforehand whether a place is allowed. The two colours for it follow the colour vision setting.

## UI

- [UI_Building_Menu](../../05_UI/Screens/UI_Building_Menu.md), [UI_Hud_Hints](../../05_UI/Hud/UI_Hud_Hints.md)
- The preview of an object on the grid while it is placed has no doc yet ([_UI_Flow › Designed Without a Doc](../../05_UI/_UI_Flow.md#designed-without-a-doc)).

## Dependencies

- [M_Material_Processing](M_Material_Processing.md): the stations and their recipes, and what a fire does to a neighbour.
- [M_Inventory](../Inventory/M_Inventory.md): the scene inventory that takes what a station drops.
- [M_Research](../Progression/M_Research.md): which stations the team may build.
- [M_Material_Storage](M_Material_Storage.md): the stores that are built beside the stations.
- [M_Material_Transport](M_Material_Transport.md): the lines that lie on the grid.

## Used By

- [F05_Shop_Progression](../../01_Features/F05_Shop_Progression.md)
