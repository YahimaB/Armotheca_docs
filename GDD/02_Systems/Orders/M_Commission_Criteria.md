---
id: M_Commission_Criteria
type: mechanic
system: Orders
status: Draft
---

# Commission Criteria

> **System:** [_Orders_System](_Orders_System.md) · **Technical:** [_Orders_Module › What a Letter Asks For](../../../Technical_Design/Orders/_Orders_Module.md#what-a-letter-asks-for), [What the Team Can Make](../../../Technical_Design/Orders/_Orders_Module.md#what-the-team-can-make)

## Summary

A letter asks for a weapon by a few criteria, and a weapon fits only if it meets all of them.

## The Criteria

| Criterion | Example | In a letter | A weapon meets it when |
| --- | --- | --- | --- |
| Weapon | Sword, Wand or Staff | Always | It is one |
| Quality | At least Masterwork | Always | Its tier is that one or a higher one ([M_Quality › Quality Tiers](../Crafting/M_Quality.md#quality-tiers)) |
| Element | Burn | Some | It carries this modifier ([M_Weapon_Modifiers](../Crafting/M_Weapon_Modifiers.md)) |
| Shape or Action | Long, or Pierce | Some | It carries this modifier |
| Material | Ebony, or Star-steel | Some | One of its two components is made of it ([M_Quality › Stocks](../Crafting/M_Quality.md#stocks)) |
| Pieces | 3 | Some, otherwise one | So many weapons were sent, each of which meets all the others ([M_Letter_Flow › Several Pieces](M_Letter_Flow.md#several-pieces)) |

- **A weapon is judged in this order,** and the first criterion it fails is the reason the player is told.
- **More than was asked is fine:** a better tier, a modifier or a material that the letter does not name never spoils a weapon.
- **A letter names no Base Damage.** It follows from the metal or the essence alone ([M_Quality › The Two Stats](../Crafting/M_Quality.md#the-two-stats)), so a letter names that instead.
- **Which criteria a letter uses, and how often,** depends on its client ([Orders › Demands](../../06_Balancing/Orders.md#demands)). Whether it names an Element, a Shape or an Action, and a material is drawn each by itself.
- **A named material** is that of the foundation as often as that of the payload, and a Shape is named as often as an Action.

## Only What the Team Can Make

A letter never asks for something the workshop cannot make.

- **A letter begins with a weapon the team could make,** and then asks for some of its properties. So its criteria can always be met together.
- **What the team can make follows from the stations that stand** ([M_Station_Building](../Building/M_Station_Building.md)): every material that they make from raws, step by step, and every component, weapon and modifier made from those. So a new station brings letters that ask for what it can do.
- **Only what is researched counts:** a work or a modifier that the team has not researched is in no letter ([M_Research](../Progression/M_Research.md)).
- **The raws are those the merchant sells** ([M_Void_Merchant › The Goods](../Progression/M_Void_Merchant.md#the-goods)), until the realms are back ([Waits for Later Steps](#waits-for-later-steps)).
- **A letter that lies on the board stays,** also when a station it needs is taken down: the team has promised it, and can build the station again.

## Tunable Parameters

Values: [Orders › Demands](../../06_Balancing/Orders.md#demands)

## UI

- [UI_Letter_Commission_Board](../../05_UI/Screens/UI_Letter_Commission_Board.md): the criteria of a letter, and why a weapon was rejected.

## Dependencies

- [M_Quality](../Crafting/M_Quality.md), [M_Weapon_Modifiers](../Crafting/M_Weapon_Modifiers.md): what a weapon is judged by.
- [M_Material_Processing](../Processing/M_Material_Processing.md): the stations that say what can be made.
- [M_Station_Building](../Building/M_Station_Building.md): which stations the team has.
- [M_Research](../Progression/M_Research.md), [M_Void_Merchant](../Progression/M_Void_Merchant.md): what is researched, and which raws there are.

## Used By

- [F01_Commissions](../../01_Features/F01_Commissions.md)

## Waits for Later Steps

What the design of criteria holds on `master` and this branch does not have yet ([Rebuild_Plan](../../../Development_Phases/Rebuild_Plan.md#the-order)).

- **Raws only from the doors the team owns:** with Exploration.
- **A treatment that has run out does not count,** one with an expedition left does; on a client's weapon nothing fades. With Exploration, which brings the fading.
