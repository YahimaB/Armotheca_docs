---
id: Processing
type: balancing
system: Processing
status: Draft
---

# Processing Balancing

> **System:** [_Processing_System](../02_Systems/Processing/_Processing_System.md)

Values marked `*` are initial values not yet validated by playtest.

How long a unit lasts, and how many units a stack holds: [Inventory › Clocks](Inventory.md#clocks), [Stack Sizes](Inventory.md#stack-sizes).

**Contents:** [Stations](#stations) · [Strikes](#strikes) · [Lumps](#lumps) · [Fires](#fires)

## Stations

Owner: [M_Material_Processing](../02_Systems/Processing/M_Material_Processing.md)

One job of each station. A station whose works differ has the time of each. "Alone" begins by itself and needs nobody; every other word is what a player does in a hold. What a job takes and gives: [_Item_List › Materials](../03_Entities/Items/_Item_List.md#materials) and [Components](../03_Entities/Items/_Item_List.md#components). For a component it is the time of all its strikes together. Working a modifier in is a job of the station that makes the component ([M_Weapon_Modifiers › Working One In](../02_Systems/Crafting/M_Weapon_Modifiers.md#working-one-in)). The assembly bench: [Crafting › Assembly](Crafting.md#assembly).

| Station | Work | Duration | Max players | Fire |
| --- | --- | --- | --- | --- |
| Cinder Kiln | Alone | 10 s* |  | Own |
| Emberheart Forge | Pump | 4 s* | 2* | Living coal |
| Ember Stand | Alone | 4 s* |  | Hearth |
| Rune Anvil | Hammer | 3 s* | 1* |  |
| Carving Spindle | Turn | 3 s* | 1* |  |
| Bramble Vat | Alone | 20 s* |  |  |
| Whirling Cauldron | Stir | 5 s* (Hide Glue, Smoke Ink), 6 s* (Maelstrom Draught, Frost Draught) | 2* | Hearth |
| Essence Extractor | Alone | 8 s* |  |  |
| Drawing Eye | Pull | 4 s* | 1* |  |
| Rivet Stamp | Stamp | 3 s* | 1* |  |
| Spirit Stand | Bind | 4.5 s* (Core), 3 s* (a modifier) | 1* |  |
| Mingling Crucible | Stir | 6 s* (Molten Steel), 8 s* (Star-steel) | 2* | Hearth |
| Casting Bed | Alone | 12 s* |  |  |
| Grinding Maw | Grind | 5 s* (Flux, Brimstone Powder), 4 s* (Blasting Powder) | 2* |  |
| Essence Alembic | Alone | 12 s* |  | Hearth |
| Sky Stand | Alone | 10 s* (Moonwater, Blessed Steel), 6 s* (Charged Shard) |  |  |
| Quenching Font | Alone | 2 s* |  |  |
| Shadow Stand | Alone | 10 s* (Blighted Steel, Hexed Steel), 5 s* (Spent Shard) |  |  |
| Crystal Garden | Alone | 30 s* |  |  |
| Filament Loom | Wind | 5 s* | 1* |  |
| Prism Stand | Alone | 8 s* |  |  |
| Transmutation Circle | Alone | 15 s* |  |  |
| Smoke Snare | Alone | 2 s* |  |  |
| Rune Scriber | Inscribe | 6 s* | 1* |  |
| Sand Hearth | Blow | 5 s* | 1* | Hearth |
| Frost Stand | Alone | 6 s* |  |  |
| Ward Stand | Alone | 6 s* |  |  |
| Mirror Circle | Alone | 15 s* |  |  |
| Thaw Font | Alone | 15 s* |  |  |
| Slime Vat | Alone | 25 s* |  |  |
| Twining Forge | Fold | 6 s* | 2* | Hearth |
| Hourglass Stand | Alone | 30 s* (Aged Vitriol), 15 s* (Living Graft) |  |  |

Speed of each extra player: [Interaction › Continuous Interaction](Interaction.md#continuous-interaction).

## Strikes

Owner: [M_Processing_Mini_Game](../02_Systems/Processing/M_Processing_Mini_Game.md)

| Parameter | Value | Notes |
| --- | --- | --- |
| Strikes per component | 3* | The time of the job is shared equally among them |
| Base Quality | 60* | So three plain strikes give a Standard component |
| Perfect strike | +13 Quality* | Three of them give a Flawless one |
| Good strike | +5 Quality* |  |
| Off-beat strike | −8 Quality* |  |
| Perfect zone | 70–85% of the bar* |  |
| Good zone | 60–93% of the bar* | The perfect zone lies in it |
| Letting go is a strike from | 40% of the bar* | Before that the hammer is put down |

## Lumps

Owner: [M_Material_Processing › Softening a Lump](../02_Systems/Processing/M_Material_Processing.md#softening-a-lump)

| Parameter | Value | Notes |
| --- | --- | --- |
| Softening a lump | 0.5 of the work's duration* | Of the work that made the paste or the metal |

## Fires

Owner: [M_Material_Processing › Fires](../02_Systems/Processing/M_Material_Processing.md#fires)

| Parameter | Value | Notes |
| --- | --- | --- |
| Jobs per piece of Charcoal | 4* |  |
| Glow | 60 s* | Then the hearth is dark and needs an ember |

## Waits for Later Steps

What the sheet holds on `master` and this branch does not have yet ([Rebuild_Plan](../../Development_Phases/Rebuild_Plan.md#the-order)).

- **Station building** (what a station costs, the grid and the size of each station) and **how long Blasting Powder holds out beside a lit fire:** with Building.
- **Transport:** the perches of a station and a storage, the pace of an imp, the speed and the reach of a line, merging helpers.
- **How long the Spirit Stand takes for a helper,** which it makes without hands (8 s*): with Transport.
