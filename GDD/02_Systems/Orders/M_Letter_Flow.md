---
id: M_Letter_Flow
type: mechanic
system: Orders
status: Draft
---

# Letter Flow

> **System:** [_Orders_System](_Orders_System.md) · **Technical:** [_Orders_Module › Letters](../../../Technical_Design/Orders/_Orders_Module.md#letters), [Delivery](../../../Technical_Design/Orders/_Orders_Module.md#delivery)

## Summary

How a letter arrives, how a weapon is sent in answer to it, and what comes of that.

**Contents:** [Arrival](#arrival) · [On the Board](#on-the-board) · [Sending a Weapon](#sending-a-weapon) · [Several Pieces](#several-pieces) · [Pay](#pay) · [A Missed Letter](#a-missed-letter)

## Arrival

Letters come by themselves for as long as the board has room.

- **How many letters the board holds depends on the team:** a few for one player, and more for each further player ([Orders › Letter Rules](../../06_Balancing/Orders.md#letter-rules)). So a lone player is not buried in letters nobody can answer. When a player leaves, the letters that are there stay; no new one comes until there is room again.
- **The next letter comes a while after the last one came or left.** So a team that has just sent a weapon can take a breath.
- **Who writes** is drawn from the clients that know of the workshop, some more often than others ([_Client_Roster](../../03_Entities/NPCs/Clients/_Client_Roster.md)). A client knows of it from a certain reputation on, and goes quiet again when the team falls below that.
- **The first letter of a session is an easy one.** It is from the Adventurers Guild, asks for a sword, and waits much longer than the letters of the Guild do otherwise.

## On the Board

- **Every player can read every letter at any time,** at the board of the [E_Mailbox_Nexus](../../03_Entities/Props/Interactive/E_Mailbox_Nexus/E_Mailbox_Nexus.md). A letter is no item: nobody can take it away or lose it.
- **Nobody has to accept a letter.** Every letter on the board counts, so leaving one alone is a choice that has its price.
- **Each player can pin one letter** and see on the way what it asks for ([UI_Pinned_Letter](../../05_UI/Hud/UI_Pinned_Letter.md)). It is a note for that player alone and changes nothing about the letter.
- **A letter has a deadline from the moment it arrives.** It runs on whatever the team does.

## Sending a Weapon

A player picks a letter and a finished weapon, and sends the one in answer to the other.

- **The weapon comes out of the player's backpack.** A weapon in a weapon slot is the player's own and is not offered: it has to be put into the backpack first ([M_Inventory_Player › Weapon Slots](../Inventory/M_Inventory_Player.md#weapon-slots)).
- **The game does not say whether the weapon fits.** The player compares it with the letter. That is the risk of the job, and at a strict client a costly one.
- **The client judges at once,** by every criterion of the letter ([M_Commission_Criteria](M_Commission_Criteria.md)).
- **A weapon that fits is gone.** It leaves with everything it carries.
- **A weapon that does not fit is rejected:** it stays in the backpack, the player is told the first thing that is wrong with it, and a strict client takes reputation for the attempt ([Orders › Clients](../../06_Balancing/Orders.md#clients)). The letter stays on the board, and its deadline runs on.

## Several Pieces

A letter can ask for more than one weapon.

- **The pieces are sent one by one,** by any player.
- **Each piece has to fit the letter.** The pieces need not be equal to each other: where the letter names no material, one may be of iron and the next of Star-steel.
- **The letter pays when the last piece has arrived.** Pieces of a letter that is missed are lost.

## Pay

- **A letter says what it pays from the start,** in gold and in reputation. Both go to the whole team ([M_Currencies](../Progression/M_Currencies.md)).
- **A letter pays more for what is harder to make:** for a higher Quality tier, for the named material of a payload that hits harder, and for every named modifier. Each of these multiplies the price, and each piece adds to it.
- **A named material never lowers the price,** and a named timber does not raise it.
- **Flawless work pays a bonus in gold where the letter asked for less.** With several pieces every one of them has to be Flawless. A letter that asks for Flawless has it in its price already.

## A Missed Letter

A letter whose deadline passes leaves the board. What that costs in reputation depends on the client; some forgive it.

## Tunable Parameters

Values: [Orders › Letter Rules](../../06_Balancing/Orders.md#letter-rules), [Clients](../../06_Balancing/Orders.md#clients), [Pay](../../06_Balancing/Orders.md#pay)

| Parameter | Meaning |
| --- | --- |
| Letters on the board | For one player, and for each further player |
| Time to the next letter | Drawn anew each time |
| Deadline of the first letter | In place of the one its client would give |
| Lifespan, pieces, pay and penalties | Set by the client |

## Edge Cases

- **Two players answer the same letter at the same moment:** the first weapon counts. If the letter is fulfilled with it, the second weapon stays in its player's backpack.
- **The deadline passes while a player looks at the letter:** it leaves the board in front of them, and nothing is sent.
- **A player who leaves** takes the weapons in their backpack with them; what was sent stays sent.

## Feedback

Every player hears what becomes of a letter ([UI_Messages](../../05_UI/Hud/UI_Messages.md)): it has arrived, a piece was taken, it was paid, a weapon was rejected, it was missed.

## UI

- [UI_Letter_Commission_Board](../../05_UI/Screens/UI_Letter_Commission_Board.md), [UI_Mailbox_Marker](../../05_UI/World/UI_Mailbox_Marker.md), [UI_Pinned_Letter](../../05_UI/Hud/UI_Pinned_Letter.md), [UI_Messages](../../05_UI/Hud/UI_Messages.md), [UI_Treasury](../../05_UI/Hud/UI_Treasury.md)

## Dependencies

- [M_Currencies](../Progression/M_Currencies.md): the treasury a letter pays into, and the reputation that decides who writes.
- [M_Inventory_Player](../Inventory/M_Inventory_Player.md): the backpack a weapon comes out of.
- [M_Quality](../Crafting/M_Quality.md): the tiers a letter asks for and pays by.

## Used By

- [F01_Commissions](../../01_Features/F01_Commissions.md)

## Waits for Later Steps

What the design of letters holds on `master` and this branch does not have yet ([Rebuild_Plan](../../../Development_Phases/Rebuild_Plan.md#the-order)).

- **Letters while a team is on an expedition:** the deadlines run on there too. With Exploration.
- **Saving the letters:** with Progression. Until then a session begins with an empty board.
