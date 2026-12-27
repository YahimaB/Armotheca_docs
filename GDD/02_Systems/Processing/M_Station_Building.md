---
id: M_Station_Building
type: mechanic
system: Processing
status: Draft
---

# Station Building

> **System:** [_Processing_System](_Processing_System.md) · **Technical:** [_Automation_Module › Building](../../../Technical_Design/Automation/_Automation_Module.md#building)

## Summary

The team builds the stations it has researched, as many as it wants, and arranges them on a grid in the Workshop Hall and in its void rooms.

## Rules

1. The building menu has an entry for every researched station ([M_Research](../Progression/M_Research.md)): its name, a short description, the materials it accepts and its building cost. Stations that are not researched yet are listed dark, with the tier they belong to.
2. The accepted materials come from the station's recipes ([M_Resource_Processing](M_Resource_Processing.md)).
3. **A building cost is raw materials only**, taken from the workshop's shelves. Gold buys no stations. A station costs raws of its own tier, so building it is the first use of a new realm.
4. **The same station can be built again.** A second Rune Anvil is the answer to a bottleneck and needs no second research.
5. **Two kinds of floor take stations:** the building floor of the Workshop Hall, around the Assembly Bench, and the floor of every void room. All stations may stand on either. Imps work only in void rooms ([M_Material_Transport](M_Material_Transport.md)), so the hall stays the place for hand work and short ways.
6. **Placing:** a player chooses a station in the menu, sees it in front of them on the grid, turns it and sets it down. The cost is paid at that moment, and the station stands at once. Rules of the grid (free cells, a standing cell in front, nothing cut off): [Prototype: Void Factory › Building Grid](../../../Development_Phases/Prototype_Void_Factory.md#building-grid).
7. **Moving is free, and taking down gives everything back.** An empty station can be lifted and set down elsewhere on its floor, or taken down for its full cost. Trying a layout never costs anything but time.
8. Links and stores are in the same menu, under the station that brings their state, and cost nothing ([M_Material_Transport](M_Material_Transport.md)).
9. The five stations of Tier I and the Assembly Bench stand in the hall when a campaign starts. The Assembly Bench of the hall cannot be moved.

## Player Input

| Key | Gamepad | Action |
| --- | --- | --- |
| `B` | D-pad up | Open the building menu |
| Interact | — | Set the station down |
| `R` | Right shoulder | Turn it by a quarter |
| Drop | — | Put it back: nothing is built, nothing is paid |
| `B`, while carrying something that stood already | D-pad up | Take it down for its full cost |

An object that already stands is lifted by a hold at the grip on its front corner, with empty hands. Building needs empty hands too.

## Tunable Parameters

Values: [Processing › Station Building](../../06_Balancing/Processing.md#station-building)

| Parameter | Meaning |
| --- | --- |
| Materials | Raw resources taken from storage, per tier |

## Edge Cases

- **The last materials are used by somebody else while a player looks for a place:** nothing is built, and the player sees what is missing.
- **A station with a Bound Tool on it is taken down:** the tool drops beside it, and so does whatever lies on its leftover tray.
- **An imp's route or a link loses one of its places:** the route or the link is gone; the imp goes back to sleep.

## UI

- [UI_Building_Menu](../../05_UI/Screens/UI_Building_Menu.md), [UI_Hud_Hints](../../05_UI/Hud/UI_Hud_Hints.md)

## Dependencies

- [M_Resource_Processing](M_Resource_Processing.md): the stations and their recipes.
- [M_Research](../Progression/M_Research.md): which stations the team may build.

## Used By

- [F05_Shop_Progression](../../01_Features/F05_Shop_Progression.md)
