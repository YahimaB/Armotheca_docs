---
id: M_Weapon_Naming
type: mechanic
system: Crafting
status: Draft
---

# Weapon Naming

> **System:** [_Crafting_System](_Crafting_System.md) · **Technical:** [_UI_Module › Names of Units](../../../Technical_Design/UI/_UI_Module.md#names-of-units)

## Summary

Weapons and components are named by what they are made of. Nobody types a name, and a name never says more than the item is.

## Rules

- **A weapon** is `[Payload stock] [Foundation timber] [Category]`: *Star-steel Ebony Sword*, *Wraith Willow Wand*.
- **A component and a Turned Shaft** are `[Stock] [Item]`: *Star-steel Blade*, *Ebony Hilt*, *Ash Turned Shaft*.
- **Treatments join the name of a weapon while they last:** the Element before it, the Action after it. A Star-steel Ebony Sword with Burn and Chain is a *Burning Star-steel Ebony Sword of Chain*. When a treatment is gone, so is its word.
- **Basic and Shape modifiers are not in the name.** The details of the item list every modifier ([UI_Weapon_Modifiers](../../05_UI/Widgets/UI_Weapon_Modifiers.md)).

### Words for Stocks

A stock goes by a short word, so that a name stays readable.

| Stock | Word |
| --- | --- |
| Iron Ingot | Iron |
| Cast Steel | Cast Steel |
| Star-steel | Star-steel |
| Layered Billet | Layered |
| Verdant Essence | Verdant |
| Salamander Essence | Salamander |
| Wraith Essence | Wraith |
| Void Essence | Void |
| Ironwood | Ironwood |
| Ash Wood | Ash |
| Ebony | Ebony |
| Willow | Willow |

### Words for Elements

| Element modifier | Word |
| --- | --- |
| Burn | Burning |
| Hex | Hexing |
| Shock | Shocking |
| Quell | Quelling |
| Chill | Chilling |
| Sunder | Sundering |

## UI

- Every place that names an item: [UI_Interaction_Prompt](../../05_UI/Hud/UI_Interaction_Prompt.md), [UI_Backpack](../../05_UI/Screens/UI_Backpack.md), [UI_Weapon_Slots](../../05_UI/Hud/UI_Weapon_Slots.md), [UI_Assembly_Bench](../../05_UI/Screens/UI_Assembly_Bench.md).

## Used By

- [F02_Weapon_Crafting](../../01_Features/F02_Weapon_Crafting.md)
