---
id: M_Carry_Model
type: mechanic
system: Interaction
status: Draft
---

# Carry Model

> **System:** [_Interaction_System](_Interaction_System.md) · **Technical:** [_Interaction_Module › Player Components](../../../Technical_Design/Interaction/_Interaction_Module.md#player-components)

## Summary

Each player has three places to hold things: hands, four weapon slots and a backpack.

## Rules

| Place | Holds | Notes |
|---|---|---|
| **Hands** | One item of any kind (raw resource, processed component, finished weapon, letter) | Visible in the character's hands. A weapon is held in the fighting hand. What full hands block: [_Movement_System › Interactions](../Movement/_Movement_System.md#interactions). |
| **Weapon slots** | Two swords and two wands; a staff counts as a wand | Keys 1–4, one per slot. Shown on the HUD. |
| **Backpack** | Any item that can be carried, one per slot | Not connected to the weapon slots. Opened as a screen; not on the HUD. |

1. **Drawing a weapon:** the key of a weapon slot swaps the hands with that slot. With empty hands it draws the weapon; with a weapon of the slot's kind in the hands it puts it away, or swaps the two. With anything else in the hands nothing happens.
2. **Attacks use the weapon in the hands.** With empty hands, an attack draws the weapon that was drawn last, or else the first filled slot.
3. **A drawn weapon gets out of the way:** when a player takes an item into the hands while holding a weapon, the weapon goes back to a free slot of its kind first. Without a free slot nothing is taken.
4. Any weapon picked up from the world goes into the **hands** first (it may be a commission to deliver).
5. In the backpack screen, choosing a slot swaps the hands with it: this puts items in and takes them out. A weapon slot only takes a weapon of its kind.
6. Loose drops from nodes and mobs go into the backpack of any player who walks over them, or can be picked up into hands.
7. The backpack can be emptied into the [E_Aether_Chute](../../03_Entities/Props/Interactive/E_Aether_Chute/E_Aether_Chute.md) in a realm or onto the storage shelves in the workshop, one item per press or all at once with a hold. Only what the receiver accepts leaves the backpack: the workshop's shelves and the void room's supply hatch take raw resources, the chute takes everything; parts and weapons stay in their slots.
8. Weapons in the slots are not cargo: they stay with the player when cargo is dropped. What happens to the cargo of a player who bleeds out: [M_Health_And_Downed](../Combat/M_Health_And_Downed.md).
9. When a player leaves the session, their hands, backpack and weapon slots drop where they stood.
10. Every player starts with a starter sword in the first sword slot.

## Player Input

| Key | Gamepad | Action |
|---|---|---|
| `1`–`4` | North button: the next filled slot | Swap the hands with a weapon slot |
| `I` | View button | Open the backpack |

## Tunable Parameters

Values: [Interaction › Carry Model](../../06_Balancing/Interaction.md#carry-model)

## UI

- [UI_Weapon_Slots](../../05_UI/Hud/UI_Weapon_Slots.md), [UI_Backpack](../../05_UI/Screens/UI_Backpack.md), [UI_Hud_Hints](../../05_UI/Hud/UI_Hud_Hints.md), [UI_Interaction_Prompt](../../05_UI/Hud/UI_Interaction_Prompt.md). Hands display: [_UI_Flow › Built Without a Doc](../../05_UI/_UI_Flow.md#built-without-a-doc).

## Dependencies

- [M_Walk](../Movement/M_Walk.md): carrying slows movement.

## Used By

- [F02_Weapon_Crafting](../../01_Features/F02_Weapon_Crafting.md), [F03_Expeditions](../../01_Features/F03_Expeditions.md)

## Open Questions

- Backpack size: fixed, or upgradable through shop progression?
- Should the gamepad reach each slot directly (a radial menu) instead of stepping through them?
