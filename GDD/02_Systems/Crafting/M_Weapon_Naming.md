---
id: M_Weapon_Naming
type: mechanic
system: Crafting
status: Draft
---

# Weapon Naming

> **System:** [_Crafting_System](_Crafting_System.md) · **Technical:** [_Crafting_Module › Reference Code](../../../Technical_Design/Crafting/_Crafting_Module.md#unity-c-reference-code)

## Summary

Weapons are named automatically from their materials.

## Rules

1. Pattern: `[Payload stock] [Foundation timber] [Category]`, e.g. *Star-steel Ebony Sword*, *Wraith Willow Wand*.
2. **Treatments join the name while they last:** the Element before it, the Action after it. A Star-steel Ebony Sword with Burn and Chain is a *Burning Star-steel Ebony Sword of Chain*. When a treatment is gone, so is its word.

   | Element modifier | Word |
   | --- | --- |
   | Burn, Hex, Shock, Quell, Chill, Sunder | Burning, Hexing, Shocking, Quelling, Chilling, Sundering |

3. Basic and Shape modifiers are not in the name; the weapon shows them by its form and its details.

## UI

- [UI_Assembly_Bench](../../05_UI/World/UI_Assembly_Bench.md): preview title.

## Used By

- [F02_Weapon_Crafting](../../01_Features/F02_Weapon_Crafting.md)
