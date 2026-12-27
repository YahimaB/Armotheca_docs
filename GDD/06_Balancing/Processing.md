---
id: Processing
type: balancing
system: Processing
status: Draft
---

# Processing Balancing

> **System:** [_Processing_System](../02_Systems/Processing/_Processing_System.md)

Values marked `*` are initial values not yet validated by playtest.

Values of the cut stations live on in the stations that took their jobs: the Anvil in the Rune Anvil, Lathe and Carving Bench in the Carving Spindle, the Purity Distiller in the Spirit Stand.

**Contents:** [Stations](#stations) · [Station Building](#station-building) · [Clocks](#clocks) · [Transport](#transport) · [Anvil Strike](#anvil-strike) · [Carving](#carving) · [Holding the Spirit](#holding-the-spirit) · [Accessibility](#accessibility)

## Stations

Owner: [M_Resource_Processing](../02_Systems/Processing/M_Resource_Processing.md)

One job of each station. "Alone" starts by itself and needs nobody; every other kind of work is a hold by a player or a Bound Tool. Timed work has its own tables below. What a job takes and gives: [_Item_List › Materials](../03_Entities/Items/_Item_List.md#materials).

| Station | Tier | Work | Duration | Max players | Fire burns |
| --- | --- | --- | --- | --- | --- |
| Cinder Kiln | I | Alone | 10 s* | — | Own wood |
| Emberheart Forge | I | Pump | 4 s* | 2* | In the recipe |
| Ember Stand | I | Alone | 4 s* | — | Charcoal |
| Rune Anvil | I | Hammer (Forged Head, modifiers); strikes (Blade) | 3 s* | 1* | — |
| Carving Spindle | I | Turn (Turned Shaft, modifiers); polish and cuts (Hilt, shafts) | 3 s* | 1* | — |
| Bramble Vat | II | Alone | 20 s* | — | — |
| Binding Cauldron | II | Stir | 5 s* | 2* | Charcoal |
| Drawing Eye | II | Pull | 4 s* | 1* | — |
| Rivet Stamp | II | Stamp | 3 s* | 1* | — |
| Spirit Stand | II | Alone (Bound Tool); hold the spirit (Core); bind (modifiers) | 8 s* | 1* | — |
| Mingling Crucible | III | Stir | 6 s* | 2* | In the recipe |
| Casting Bed | III | Alone | 12 s* | — | — |
| Grinding Maw | III | Grind | 5 s* | 2* | — |
| Powder Mortar | III | Grind | 4 s* | 1* | — |
| Essence Alembic | IV | Alone | 12 s* | — | Charcoal |
| Whirling Cauldron | IV | Stir | 6 s* | 2* | — |
| Moon Stand | IV | Alone | 10 s* | — | — |
| Quenching Font | IV | Alone | 2 s* | — | — |
| Blight Stand | IV | Alone | 10 s* | — | — |
| Hex Stand | IV | Alone | 10 s* | — | — |
| Crystal Garden | V | Alone | 30 s* | — | — |
| Storm Stand | V | Alone | 6 s* | — | — |
| Filament Loom | V | Wind | 5 s* | 1* | — |
| Prism Stand | V | Alone | 8 s* | — | — |
| Transmutation Circle | V | Alone | 15 s* | — | — |
| Star Crucible | V | Stir | 8 s* | 2* | Charcoal |
| Wisp Snare | VI | Alone | 2 s* | — | — |
| Ink Cauldron | VI | Stir | 5 s* | 2* | — |
| Rune Scriber | VI | Inscribe | 6 s* | 1* | — |
| Sand Hearth | VI | Blow | 5 s* | 1* | Charcoal |
| Dawn Stand | VI | Alone | 10 s* | — | — |
| Frost Stand | VII | Alone | 6 s* | — | — |
| Ward Stand | VII | Alone | 6 s* | — | — |
| Mirror Circle | VII | Alone | 15 s* | — | — |
| Thaw Font | VII | Alone | 15 s* | — | — |
| Winter Cauldron | VII | Stir | 6 s* | 2* | — |
| Slime Vat | VIII | Alone | 25 s* | — | — |
| Ouroboros Circle | VIII | Alone | 15 s* | — | — |
| Twining Forge | VIII | Fold | 6 s* | 2* | Charcoal |
| Bloom Stand | VIII | Alone | 15 s* | — | — |
| Hollow Stand | VIII | Alone | 5 s* | — | — |
| Hourglass Stand | VIII | Alone | 30 s* | — | — |

| Parameter | Value | Notes |
| --- | --- | --- |
| Speed bonus per extra player | [Interaction › Continuous Interaction](Interaction.md#continuous-interaction) |  |
| Working a modifier in | 4 s* | At all three component stations |
| Softening a set lump | Half the station's duration* | At the station that made it |
| Pace of a Bound Tool | 0.5 of a player* | Timed work counts as 4 s of a player's work* |
| Leftover tray | 4 units* | Slag and Taint |

## Station Building

Owner: [M_Station_Building](../02_Systems/Processing/M_Station_Building.md)

| Tier of the station | Materials |
| --- | --- |
| I | 4 Iron Ore, 4 Bog Oak* |
| II | 4 Iron Ore, 2 Thorned Pelt* |
| III | 4 Obsidian, 2 Brimstone* |
| IV | 4 Obsidian, 2 Salamander Ichor* |
| V | 4 Quartz, 2 Star Metal* |
| VI | 4 Quartz, 2 Brimstone* |
| VII | 4 Glacial Ice-Ore, 2 Willow* |
| VIII | 4 Star Metal, 2 Void Slime Core* |

Links and stores cost nothing.

## Clocks

Owner: [M_Material_States](../02_Systems/Processing/M_Material_States.md), [M_Material_Transport](../02_Systems/Processing/M_Material_Transport.md)

How long a unit lasts once it leaves the station that made it. A walking player carries at about 3.4 m/s, an imp walks at 2 m/s.

| Clock | Time | What is left |
| --- | --- | --- |
| Hot | 45 s* | The plain metal |
| Cold | 60 s* | The plain steel or Shard; a frozen block turns back into its liquid |
| Charged | 60 s* | A plain Shard |
| A paste sets | 25 s* | A lump |
| A molten metal sets | 3 s* | A lump. About ten steps of a player, three cells of an imp |
| A wisp thins out | 45 s* | Nothing |
| An ember dies | 20 s* | Nothing |
| Pure beside something Tainted or an essence holder | 8 s* | The same material without Pure |
| Volatile beside a lit fire | 8 s* | It bursts |

## Transport

Owner: [M_Material_Transport](../02_Systems/Processing/M_Material_Transport.md)

| Parameter | Value | Notes |
| --- | --- | --- |
| Raw Shelf | 60 units* | One raw |
| Rack | 12 units* | Solids |
| Lidded Pot | 4 units* | Pastes; the clock starts anew when a unit is taken out |
| Bin | 8 units* | Powders |
| Tank | 8 units* | Liquids |
| Jobs per piece of Charcoal | 4* | A hearth holds two pieces |
| A hearth glows on | 60 s* | Then it needs an ember |
| Channel, Hopper | One unit per second* |  |
| Pipe | One unit every 2 s, 4 m/s* |  |
| Sweeping up a pile | 1.5 s* |  |
| Burst | Throws everything within 3 m back by 4 m* | No damage |

## Anvil Strike

Owner: [M_Processing_Mini_Game](../02_Systems/Processing/M_Processing_Mini_Game.md)

| Parameter | Value | Notes |
| --- | --- | --- |
| Strikes | 3 |  |
| Base Quality | 50 |  |
| Perfect strike | +15 Quality |  |
| Good strike | +5 Quality |  |
| Off-beat strike | −5 Quality |  |
| Cursor speed | 0.9 sweeps per second* |  |
| Perfect zone | 16% of the gauge* |  |
| Good zone | 8% on each side of the Perfect zone* |  |

## Carving

Owner: [M_Processing_Mini_Game](../02_Systems/Processing/M_Processing_Mini_Game.md)

| Parameter | Value | Notes |
| --- | --- | --- |
| Polishing | 2.5 s* | Up to 2 helpers; comes before the cuts |
| Cuts | 3* | Timed like anvil strikes, with the same zones |
| Cursor speed | 0.8 sweeps per second* |  |
| Base Quality | 60* |  |
| Perfect / good / off-beat cut | +13 / +5 / −5 Quality* | So a foundation can be Flawless too |

## Holding the Spirit

Owner: [M_Processing_Mini_Game](../02_Systems/Processing/M_Processing_Mini_Game.md)

| Parameter | Value | Notes |
| --- | --- | --- |
| Sweet-spot hold | 4 s |  |
| Zone | 50–78% of the gauge* |  |
| Tightening / loosening | 42% / 30% of the gauge per second* |  |
| Quality for the share of time in the zone | −15 to +45* | On a base of 50 |

## Accessibility

Owner: [M_Processing_Mini_Game](../02_Systems/Processing/M_Processing_Mini_Game.md)

| Parameter | Value | Notes |
| --- | --- | --- |
| Skip baseline Quality | 60 (Standard) |  |
