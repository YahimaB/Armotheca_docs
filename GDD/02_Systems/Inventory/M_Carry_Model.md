---
id: M_Carry_Model
type: mechanic
system: Inventory
status: Draft
---

# Carry Model

> **System:** [_Inventory_System](_Inventory_System.md) · **Technical:** [_Interaction_Module › Player Components](../../../Technical_Design/Interaction/_Interaction_Module.md#player-components)

## Summary

Each player has three places to hold things: hands, two weapon slots and a backpack. They are the inventories of a player ([M_Inventory](M_Inventory.md)).

## Rules

| Place | Holds | Notes |
|---|---|---|
| **Hands** | One item of any kind (raw resource, processed component, finished weapon, letter) | Visible in the character's hands. A weapon is held in the fighting hand. What full hands block: [_Movement_System › Interactions](../Movement/_Movement_System.md#interactions). |
| **Weapon slots** | One sword and one wand or staff | Keys 1–2, one per slot. Shown on the HUD. Two slots only, so that a forecast forces a choice and the team covers the spread ([M_Horde_Forecast](../Exploration/M_Horde_Forecast.md)). |
| **Backpack** | Any solid item, one per slot | Not connected to the weapon slots. Opened as a screen; not on the HUD. |

1. **Drawing a weapon:** the key of a weapon slot swaps the hands with that slot. With empty hands it draws the weapon; with a weapon of the slot's kind in the hands it puts it away, or swaps the two. With anything else in the hands nothing happens.
2. **The weapons in the slots attack by themselves** in a realm ([M_Auto_Attack](../Combat/M_Auto_Attack.md)). A weapon in the hands does not attack: drawing one is for handing it over, placing it or delivering it.
3. **A drawn weapon gets out of the way:** when a player takes an item into the hands while holding a weapon, the weapon goes back to a free slot of its kind first. Without a free slot nothing is taken.
4. Any weapon picked up from the world goes into the **hands** first (it may be a commission to deliver).
5. In the backpack screen, choosing a slot swaps the hands with it: this puts items in and takes them out. A weapon slot only takes a weapon of its kind.
6. Loose drops from nodes and mobs go into the backpack of any player who walks over them, or can be picked up into hands.
7. The backpack can be emptied into the [E_Aether_Chute](../../03_Entities/Props/Interactive/E_Aether_Chute/E_Aether_Chute.md) in a realm or onto the storage shelves in the workshop, one item per press or all at once with a hold. Only what the receiver accepts leaves the backpack: the workshop's shelves take raw resources, the void room's supply hatch takes raw resources and materials, the chute takes everything; parts and weapons stay in their slots. What goes through the supply hatch lands on the room's raw shelves, in a store that holds the same material, or on the floor behind the door in its vessel. The way back is through the door, by hand.
8. Weapons in the slots are not cargo: they stay with the player when cargo is dropped. What happens to the cargo of a player who bleeds out: [M_Health_And_Downed](../Combat/M_Health_And_Downed.md).
9. When a player leaves the session, their hands, backpack and weapon slots drop where they stood.
10. Every player starts with a starter sword in the sword slot.
11. A material that is not a solid is carried in its vessel, one unit at a time, and a filled vessel stays in the hands: it does not go into the backpack ([Vessels](#vessels)).
12. **What sits in the backpack goes on fading.** Hot, Cold and Charged run out there as anywhere else; a slot shows how long is left. A frozen block that thaws there falls out in its Phial.

### Vessels

Only a solid is carried bare. Every other state of a material is carried in its vessel, one unit at a time ([M_Material_States › States](M_Material_States.md#states)).

| State | In the hands | What the carrier has to know |
| --- | --- | --- |
| Solid | Bare | Nothing |
| Flame | An ember in an Ember Pot | Only an ember is carried, to light a hearth that went dark ([M_Resource_Processing › Fires](../Processing/M_Resource_Processing.md#fires)) |
| Paste | Pot | It has to arrive before it sets |
| Essence | Phial | Nothing. An essence core is a solid and is carried bare |
| Molten | Ladle | It sets after a few steps |
| Powder | Sack | A player who sprints, jumps or rolls spills it as a pile on the floor |
| Liquid | Phial | Nothing |
| Vapour | Bound Smoke in its Jar | Loose smoke cannot be carried; a Smoke Snare has to catch it first |

- **Vessels are always at hand.** A player with free hands who takes a paste takes it in a Pot, and emptying the Pot frees the hands again. Nobody looks for empty vessels, builds them or puts them away. A vessel is a limit on how something is carried, never a thing to manage.
- **Every raw is a solid:** an essence comes home inside its essence core, and sap as a clot.
- **A vessel keeps nothing of what it held.**
- **A filled vessel that is dropped stays where it falls,** when its carrier is downed or leaves the session: powder falls as a pile, a paste or a molten metal goes on setting where it lies, and a liquid or an essence stays in its Phial.

What is left when a paste sets or a powder is spilled, and how it is put right: [M_Material_States › Mishaps](M_Material_States.md#mishaps). How a material travels without hands: [M_Material_Transport](../Processing/M_Material_Transport.md).

## Player Input

| Key | Gamepad | Action |
|---|---|---|
| `1`–`2` | North button: the next filled slot | Swap the hands with a weapon slot |
| `I` | View button | Open the backpack |

Taking a unit from a station or a store fills its vessel, and putting it into one empties it; both are instant interactions ([M_Instant_Interaction](../Interaction/M_Instant_Interaction.md)). A filled vessel is put down like any item. Sweeping a pile into a Sack is a short hold ([M_Continuous_Interaction](../Interaction/M_Continuous_Interaction.md)).

## Tunable Parameters

Values: [Inventory › Carry Model](../../06_Balancing/Inventory.md#carry-model)

## Feedback

What a vessel holds is seen from outside: the colour and the level in a Phial, the glow in a Ladle, the bulge of a Sack.

## UI

- [UI_Weapon_Slots](../../05_UI/Hud/UI_Weapon_Slots.md), [UI_Backpack](../../05_UI/Screens/UI_Backpack.md), [UI_Hud_Hints](../../05_UI/Hud/UI_Hud_Hints.md), [UI_Interaction_Prompt](../../05_UI/Hud/UI_Interaction_Prompt.md). Hands display: [_UI_Flow › Built Without a Doc](../../05_UI/_UI_Flow.md#built-without-a-doc).

## Dependencies

- [M_Walk](../Movement/M_Walk.md): carrying slows movement.
- [M_Material_States](M_Material_States.md): the state of a material decides its vessel.
- [M_Inventory](M_Inventory.md): the rules every inventory follows, and the floor that dropped items lie on.

## Used By

- [F02_Weapon_Crafting](../../01_Features/F02_Weapon_Crafting.md), [F03_Expeditions](../../01_Features/F03_Expeditions.md)

## Open Questions

- Backpack size: fixed, or upgradable through shop progression?
- Should the gamepad reach each slot directly (a radial menu) instead of stepping through them?
