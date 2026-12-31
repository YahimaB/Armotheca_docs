---
id: F01_Commissions
type: feature
status: Draft
priority: Must
owner:
milestone: Phase 1
pillars: [Dimensional Contract Cycle]
---

# Commissions (Customer Letters)

> **Hub:** [_Feature_List](_Feature_List.md) · **Technical:** [_Module_Map › Features](../../Technical_Design/_Module_Map.md#features)

## Purpose

Commissions are the commercial pulse and narrative context of *Armotheca*. Instead of faceless customers at a counter, orders arrive as **commission letters** through the Mailbox Nexus. Each letter has a client with a voice, clear demands, a deadline and stakes, which turns the workshop from stockpiling into focused problem-solving for the team.

## Player Experience

- **Deciding together:** players gather around the mailbox, weigh up what came in, and share out who makes what.
- **A world that answers:** each client writes in a voice of its own and wants different things.
- **Changing pace:** an SOS letter sets off a rush; an Academy letter wants patience and a steady hand.
- **Every letter is a choice:** each one on the board stakes something, so leaving one alone is a decision too.
- **Checking your own work:** the letter says what it wants and the weapon what it is; comparing the two is the player's job, and a careless delivery has a price.

## References

- **Papers, Please:** verifying several criteria against a strict set of rules.
- **Overcooked / PlateUp!:** order tickets with expiration bars, rewarding fast execution.
- **Potion Craft:** customers requesting specific effects, with a bonus for exceeding expectations.
- **Dave the Diver:** VIP events requiring specific dishes by a deadline, unlocking progression on success.

## Mechanics

- [M_Letter_Flow](../02_Systems/Orders/M_Letter_Flow.md): how a letter arrives, is answered or missed, and pays.
- [M_Commission_Criteria](../02_Systems/Orders/M_Commission_Criteria.md): what a letter can ask for.
- [M_Currencies](../02_Systems/Progression/M_Currencies.md): the gold and the reputation it pays in.
- [M_Quality](../02_Systems/Crafting/M_Quality.md): the tiers that letters ask for.
- [M_Weapon_Modifiers](../02_Systems/Crafting/M_Weapon_Modifiers.md): the modifiers that letters name.
- [M_Instant_Interaction](../02_Systems/Interaction/M_Instant_Interaction.md): reading the board.

## Entities

- [_Client_Roster](../03_Entities/NPCs/Clients/_Client_Roster.md): who writes.
- [E_Mailbox_Nexus](../03_Entities/Props/Interactive/E_Mailbox_Nexus/E_Mailbox_Nexus.md): where letters arrive and weapons leave.

## UI

- [UI_Letter_Commission_Board](../05_UI/Screens/UI_Letter_Commission_Board.md): reading the letters and sending a weapon.
- [UI_Pinned_Letter](../05_UI/Hud/UI_Pinned_Letter.md): one letter on the HUD, at the forge.
- [UI_Mailbox_Marker](../05_UI/World/UI_Mailbox_Marker.md): how many letters wait, seen from afar.
- [UI_Messages](../05_UI/Hud/UI_Messages.md): what becomes of the letters.
- [UI_Treasury](../05_UI/Hud/UI_Treasury.md): what the team has earned.

## Scope

| Item | MVP | Stretch |
| --- | --- | --- |
| Letters of the Adventurers Guild, with judging and pay | Yes | |
| All clients of the roster | Yes | |

Which phase delivers what: [Development Roadmap](../../Development_Phases/Development_Roadmap.md).

## Waits for Later Steps

What the feature holds on `master` and this branch does not have yet ([Rebuild_Plan](../../Development_Phases/Rebuild_Plan.md#the-order)).

- **One more client:** [_Client_Roster › Waits](../03_Entities/NPCs/Clients/_Client_Roster.md#waits-for-later-steps).
- **Rewards besides gold and reputation:** [M_Currencies › Waits](../02_Systems/Progression/M_Currencies.md#waits-for-later-steps).
- **Letters and expeditions, and contracts:** [_Orders_System › Waits](../02_Systems/Orders/_Orders_System.md#waits-for-later-steps).
