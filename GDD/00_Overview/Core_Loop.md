---
id: Core_Loop
type: overview
status: Draft
---

# Core Loop

> **Vision:** [Vision](Vision.md) · **Features:** [_Feature_List](../01_Features/_Feature_List.md)

## Session Loop

The four steps repeat, and a team usually works on several of them at once.

| Step | What the team does | Owner |
| --- | --- | --- |
| 1. Commission | Reviews the letters that arrive through the Mailbox Nexus, with their demands, deadlines and rewards, and decides which to fulfil | [F01_Commissions](../01_Features/F01_Commissions.md) · [M_Letter_Flow](../02_Systems/Orders/M_Letter_Flow.md) |
| 2. Expedition | Reads the forecast on a Magic Door, steps through, harvests nodes and plants rigs while a horde closes in, kills mobs for their organic ingredients and brings everything home | [F03_Expeditions](../01_Features/F03_Expeditions.md) · [F04_Combat](../01_Features/F04_Combat.md) |
| 3. Refinement & Craft | Runs raw materials through chains of stations, by hand where Quality matters, joins two parts into a weapon and gives it modifiers | [F02_Weapon_Crafting](../01_Features/F02_Weapon_Crafting.md) |
| 4. Dispatch & Progression | Sends the weapons off for gold and reputation, pays research with pattern weapons, buys new Magic Doors and gets closer to the Uber-Weapon | [M_Letter_Flow](../02_Systems/Orders/M_Letter_Flow.md) · [F05_Shop_Progression](../01_Features/F05_Shop_Progression.md) · [F06_Uber_Weapon](../01_Features/F06_Uber_Weapon.md) |

## Moment-to-Moment Loop

Move ([_Movement_System](../02_Systems/Movement/_Movement_System.md)), pick up, carry and place objects ([_Interaction_System](../02_Systems/Interaction/_Interaction_System.md)), work stations and nodes with hold interactions ([M_Continuous_Interaction](../02_Systems/Interaction/M_Continuous_Interaction.md)), and, in a realm, keep clear of the horde while the weapons in the slots attack by themselves ([_Combat_System](../02_Systems/Combat/_Combat_System.md)).

## Meta Loop

Gold from commissions buys Magic Doors, and pattern weapons pay for research, which unlocks stations and weapon modifiers tier by tier ([F05_Shop_Progression](../01_Features/F05_Shop_Progression.md), [M_Research](../02_Systems/Progression/M_Research.md)); treatments fade and the forecast turns, so the team's own weapons are never finished ([M_Weapon_Modifiers](../02_Systems/Crafting/M_Weapon_Modifiers.md)); Apex Guardians yield the four Primordial Catalysts; the Uber-Weapon ritual ends the campaign and unlocks Prestige Endless Mode ([F06_Uber_Weapon](../01_Features/F06_Uber_Weapon.md), [M_Prestige](../02_Systems/Endgame/M_Prestige.md)).

## Pacing & Anti-Downtime

Players who stay in the workshop are never stranded waiting for expedition players:

1. **Self-paced but pressured expeditions:** no time limit inside realms; letter deadlines, backpack capacity and a horde that grows with Realm Pressure push teams home, so most runs stay short while deep dives remain possible. → [_Exploration_System](../02_Systems/Exploration/_Exploration_System.md)
2. **Entry window:** a door accepts new entrants only for a short window after opening; teams decide together who goes in. → [M_Door_Lifecycle](../02_Systems/Exploration/M_Door_Lifecycle.md)
3. **Shop preparation and asynchronous work:** while combatants gather mob drops, workshop players refine stockpiled wood, smelt ores or prepare standard hilts and shafts. The [E_Aether_Chute](../03_Entities/Props/Interactive/E_Aether_Chute/E_Aether_Chute.md) keeps raw materials flowing mid-run.
4. **Member re-entry:** expedition members can step out and back in while a teammate holds the realm, so carrying cargo home or fetching a better weapon does not end the run.
5. **Omni-role flexibility:** any player can work any bench at any time, or open another owned door after missing an entry window; each owned door runs its own expedition.
