---
id: M_Research
type: mechanic
system: Progression
status: Draft
---

# Research (Technology Tree)

> **System:** [_Progression_System](_Progression_System.md) · **Technical:** [_Progression_Module](../../../Technical_Design/Progression/_Progression_Module.md)

## Summary

The team unlocks stations and weapon modifiers one by one in a technology tree of eight tiers. Research is paid with weapons the team makes, not with gold.

## Rules

![Technology tree](Technology_Tree.png)

1. **Eight tiers.** Each tier brings new raw materials, a new state or condition of matter to handle, the stations that work it, and three weapon modifiers.

   | Tier | New states | New conditions | New raws | Stations | Modifiers |
   | --- | --- | --- | --- | --- | --- |
   | **I · Fire and Iron** | Solid, Flame | Hot | Iron Ore, Bog Oak, Ironwood | Cinder Kiln, Emberheart Forge, Ember Stand, Rune Anvil, Carving Spindle | Heavy, ★ Pierce, Long |
   | **II · Hide and Glue** | Paste | Bound | Thorned Pelt, Bark, Verdant Essence | Bramble Vat, Binding Cauldron, Drawing Eye, Rivet Stamp, Spirit Stand | Swift, Impact, ★ Forked |
   | **III · Crucible and Powder** | Molten, Powder | Volatile | Brimstone, Obsidian, Ash Wood | Mingling Crucible, Casting Bed, Grinding Maw, Powder Mortar | Keen, Burn, ★ Burst |
   | **IV · Still and Bath** | Liquid | Pure, Tainted, Cursed | Salamander Ichor | Essence Alembic, Whirling Cauldron, Moon Stand, Quenching Font, Blight Stand, Hex Stand | ★ Ring, Hard, Hex |
   | **V · Charge and Crystal** | Essence | Charged, Attuned | Quartz, Star Metal, Ebony | Crystal Garden, Storm Stand, Filament Loom, Prism Stand, Transmutation Circle, Star Crucible | Shock, ★ Seeking, Slayer |
   | **VI · Mist and Glass** | Vapour | Blessed | Smoke | Wisp Snare, Ink Cauldron, Rune Scriber, Sand Hearth, Dawn Stand | ★ Chain, Focused, Quell |
   | **VII · Ice** | — | Cold, Sealed | Glacial Ice-Ore, Wraith Essence, Willow | Frost Stand, Ward Stand, Mirror Circle, Thaw Font, Winter Cauldron | Broad, ★ Echo, Chill |
   | **VIII · Rot and Renewal** | — | Living, Aged, Spent | Void Slime Core, Sap, Rejected Weapon | Slime Vat, Ouroboros Circle, Twining Forge, Bloom Stand, Hollow Stand, Hourglass Stand | Layered, ★ Hunger, Sunder |

2. **One research, one unlock.** A research unlocks one station, with the materials it makes, or one weapon modifier. A modifier group never unlocks as a whole. The vessels, links and stores of a state come with the first station that makes it ([M_Material_Transport](../Processing/M_Material_Transport.md)).
3. **Paid in weapons.** A research is paid with pattern weapons delivered to the Armoury's racks: weapons of a set kind that the team makes for the purpose. Gold buys no research and no tier.
4. **A tier opens with its raws.** The researches of a tier can be done once the team can bring home the raws the tier needs.
5. **Nothing comes from a later tier.** A material is made only from raws, leftovers and materials of its own tier or an earlier one. A modifier takes at least one material of its own tier, so it cannot be had earlier.
6. **Old materials stay in use.** Every material goes into a later material or into a modifier ([_Item_List › Materials](../../03_Entities/Items/_Item_List.md#materials)).
7. **Swords first, then wands and staves.** Tier I makes the Blade and the Hilt, so the team can make swords from the start. The Core comes with the Spirit Stand of Tier II, and with it wands and staves ([M_Resource_Processing › Components](../Processing/M_Resource_Processing.md#components)).
8. **Better stock for the same parts.** Later tiers bring new metals for Blades, new essences for Cores and new timbers for Hilts and shafts ([M_Resource_Processing › Components](../Processing/M_Resource_Processing.md#components)). None is a research of its own: a new stock can be worked as soon as the team can make or gather it. So a tier is also a reason to rebuild the first lines, not only to add to them.
9. **Every tier is worth unlocking.** A tier unlocks three modifiers, each from a different group, so each of the four groups has six. One of the three, marked ★, changes how the weapon plays and not only its numbers. No tier unlocks two modifiers that multiply each other's targets.

What each station does: [_Prop_List › Stations of the Technology Tree](../../03_Entities/Props/_Prop_List.md#stations-of-the-technology-tree). What each modifier is made from: [M_Weapon_Modifiers](../Crafting/M_Weapon_Modifiers.md).

### What the Workshop Tiers Gated

The three workshop tiers ([M_Workshop_Tiers](M_Workshop_Tiers.md)) are cut. What they gated moves as follows.

| Gate | Was | Now |
| --- | --- | --- |
| Stations | A workshop tier | The station's own research |
| Magic Doors for sale | A workshop tier | The tier that first needs the realm's raws ([Progression › Doors](../../06_Balancing/Progression.md#doors)); it moves if the sources of the raws move |
| Tower of Void Rooms, Crucible Hall | An upgrade each | Not decided |
| Client archetypes | A workshop tier | Not decided |
| Apex Arena gates | The top workshop tier | Not decided |
| Goods of the Void Merchant | The current workshop tier or below | Not decided |
| The forging ritual | The top workshop tier | Not decided |

## Tunable Parameters

Values are not set yet.

| Parameter | Meaning |
| --- | --- |
| Pattern weapon | The kind of weapon a tier's researches are paid with |
| Research cost | How many pattern weapons one research takes |

## UI

- The Armoury's racks and the tree itself have no doc yet: [_UI_Flow › Screens](../../05_UI/_UI_Flow.md#screens).

## Dependencies

- [M_Resource_Processing](../Processing/M_Resource_Processing.md): the stations and what they make.
- [M_Weapon_Modifiers](../Crafting/M_Weapon_Modifiers.md): the modifiers a research unlocks.
- [M_Assembly](../Crafting/M_Assembly.md): pattern weapons are made like any weapon.

## Used By

- [F05_Shop_Progression](../../01_Features/F05_Shop_Progression.md), [F02_Weapon_Crafting](../../01_Features/F02_Weapon_Crafting.md)

## Open Questions

- Which weapon is the pattern weapon of each tier, and how many a research costs. A candidate: a weapon of the tier's newest metal, essence or timber.
- What is researched at the start of a campaign.
- Where every raw comes from is open ([_Item_List › Gaps](../../03_Entities/Items/_Item_List.md#gaps)). The tier of each door follows from the answer.
- Whether the researches of a tier have an order among themselves, or only the tier has.
- Every gate marked "Not decided" in the table above.
- Reputation gated the workshop tiers ([M_Currencies](M_Currencies.md)): what does it gate now?
- Tier VI brings no raw of its own: its Smoke is left by the fires of Tier I. Is that enough to make the tier feel new?
- The Uber-Weapon stands outside the tree. Should the tree end in it, as a ninth tier?
