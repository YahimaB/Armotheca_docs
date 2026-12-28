---
id: Combat
type: balancing
system: Combat
status: Draft
---

# Combat Balancing

> **System:** [_Combat_System](../02_Systems/Combat/_Combat_System.md)

**Contents:** [Sword Swing](#sword-swing) · [Magic Orb](#magic-orb) · [Hit Rules](#hit-rules) · [Weapon Modifiers](#weapon-modifiers) · [Health and Downed](#health-and-downed) · [Mobs](#mobs) · [Apex Guardians](#apex-guardians)

Values marked `*` are initial values not yet validated by playtest.

## Sword Swing

Owner: [M_Sword_Swing](../02_Systems/Combat/M_Sword_Swing.md)

| Parameter | Value | Notes |
| --- | --- | --- |
| Swing interval | 0.9 s* |  |
| Arc angle / reach | 120° / 2.2 m* |  |
| Knockback | 0.4 m push, 0.2 s stagger* | Not on big enemies |

## Magic Orb

Owner: [M_Magic_Orb](../02_Systems/Combat/M_Magic_Orb.md)

| Parameter | Wand | Staff | Notes |
| --- | --- | --- | --- |
| Interval | 0.45 s* | 1.2 s* | The wand's was 0.6 s until the first pass in the arena ([below](#first-pass-in-the-arena)) |
| Orb speed | 14 m/s* | 6 m/s* |  |
| Orb radius | 0.25 m* | 0.5 m* |  |
| Range | 12 m* | 12 m* | Also the distance at which it fires |
| Enemies per orb | 1 | All in its line |  |

Base Damage comes from the essence and is the same in both: [Crafting › Payload Damage](Crafting.md#payload-damage).

## Hit Rules

Owner: [M_Hit_Rules](../02_Systems/Combat/M_Hit_Rules.md)

| Parameter | Value | Notes |
| --- | --- | --- |
| Critical hit | Double damage* | Chance: Hard, below |
| Least damage of a hit | 20% of its damage before armour, at least 1* |  |
| Lowest armour | −6* | Reached only by Sunder |

Armour and size of each mob: [Mobs](#mobs).

## Weapon Modifiers

Owner: [M_Attack_Modifiers](../02_Systems/Combat/M_Attack_Modifiers.md), [M_Element_Effects](../02_Systems/Combat/M_Element_Effects.md)

What a modifier gives, set so that each one is seen or felt in the first fight. A [forecast](Exploration.md#horde-forecast) changes the values marked "strength" of the last two groups.

| Basic | Damage | Interval | Also |
| --- | --- | --- | --- |
| Heavy | +60%* | +25%* |  |
| Swift | −20%* | −40%* |  |
| Keen | −10%* | — | Ignores armour |
| Hard | — | +10%* | 40%* chance of a critical hit |
| Slayer | Double against big enemies, −20% against others* | — |  |
| Layered | +35%* | −20%* |  |

| Shape | Sword | Wand and staff |
| --- | --- | --- |
| Long | Reach +40%* | Range +40%* |
| Forked | Two swings, 80° apart, 65% damage each* | Two orbs, 24° apart, 65% damage each* |
| Ring | 360°, 85% damage* | The orb circles at 3 m for 3 s, one round in 1.5 s; a staff's orb hits the same enemy again after 0.5 s. With Pierce a wand's orb takes three more enemies, a staff's circles twice as long* |
| Seeking | One more strike of 60° at the nearest enemy not hit, 60% damage* | The orb turns by up to 240° per second towards the nearest enemy within 8 m* |
| Focused | Reach +90%, arc 45°, damage +15%* | Range +90%, orb speed +50%, orb radius −40%, damage +15%* |
| Broad | Arc 180°, reach +15%* | Orb radius +120%* |

| On-hit Element | Strength | Lasts | Notes |
| --- | --- | --- | --- |
| Burn | 20% of the weapon's damage per second* | 3 s* |  |
| Hex | The target takes 30% more* | 4 s* |  |
| Shock | Stops the target for 0.6 s* | — | Then immune for 2.5 s* |
| Quell | The target deals 40% less* | 4 s* | Half on Apex Guardians |
| Chill | 45% slower* | 2.5 s* |  |
| Sunder | −8 armour* | 6 s* | Down to −6 |

| On-hit Action | Strength | Reach | Notes |
| --- | --- | --- | --- |
| Pierce | 70% of the hit's damage* | Sword: a line of 3 m behind the target, 1.2 m wide*. Wand: 3 more enemies*. Staff: the whole way back* | A staff's second pass deals the share |
| Impact | Pushes by 2.5 m* | The target | And staggers for 0.5 s*. Instead of the sword's own push |
| Burst | 50% of the hit's damage* | 2 m around the target* | The target itself is not hit twice |
| Chain | 50% of the hit's damage* | Jumps to 3 enemies, each within 5 m of the last* |  |
| Echo | 50% of the hit's damage* | The same target | 0.25 s later* |
| Hunger | A kill heals 2 health* | The wielder | At most 6 health per second* |

For comparison: an Iron sword does 20 damage every 0.9 s, a mite of the first realm has 18 health, a player 100.

### First Pass in the Arena

Measured on 2026-12-28 in the combat arena ([Test_Labs](../../Technical_Design/Automation/Test_Labs.md#the-combat-arena)): a player who stands still among 45 mobs of L04 (Rime Mites with 80 health, a few Hailspitters and Rimebacks), 2.4 seconds each, one try. All weapons are of Star-steel or Wraith Essence, so a mite takes two or three hits. Crowds this dense come only at high pressure; read the numbers against each other, not as promises.

| Weapon | Hits per second | Mites killed per second |
| --- | --- | --- |
| Sword, plain | 18 | 2.5 |
| Sword, Swift + Forked + Burn + Chain | 185 | 22 |
| Sword, Heavy + Ring + Chill + Impact | 40 | 15 |
| Sword, Layered + Broad + Hex + Hunger | 37 | 13 |
| Sword, Slayer + Focused + Sunder + Echo | 28 | 3.3 |
| Wand, plain (at 0.6 s) | 2 | below 0.5 |
| Wand, Layered + Forked + Burn + Burst | 97 | 14 |
| Wand, Hard + Focused + Hex + Pierce | 6 | 1.3 |
| Wand, Swift + Seeking + Shock + Chain | 12 | 0.4 |
| Staff, plain | 28 | 4.6 |
| Staff, Layered + Broad + Burn + Pierce | 53 | 20 |
| Staff, Slayer + Long + Sunder + Echo | 52 | 18 |
| Staff, Heavy + Ring + Chill + Pierce | 17 | 6.7 |
| Staff, Swift + Seeking + Shock + Hunger | 37 | 6.3 |

- **Changed:** the wand fires every 0.45 s instead of 0.6 s. Against one target it now deals about 1.7 times what a sword does, which is what it is for; in a crowd it still needs Burst, Chain or Pierce.
- **Left as it is:** Actions count per hit, so Chain and Burst are worth most on a weapon that hits many at once. A Forked sword with Chain is the strongest crowd weapon by far, and that is a build worth finding.
- **To watch:** the largest waves bring five mobs per second and player. The best builds kill three to four times as many, so pressure alone does not push such a team home ([M_Realm_Pressure › Open Questions](../02_Systems/Exploration/M_Realm_Pressure.md#open-questions)).

## Health and Downed

Owner: [M_Health_And_Downed](../02_Systems/Combat/M_Health_And_Downed.md)

| Parameter | Value | Notes |
| --- | --- | --- |
| Player health | 100* |  |
| Post-hit invulnerability | 0.5 s* |  |
| Bleed-out timer | 20 s* |  |
| Bleed-out timer when nobody inside can stand | 2.5 s* |  |
| Revive duration | 3 s |  |
| Revive health | 50% |  |

## Mobs

Owner: [_Mob_Roster](../03_Entities/Mobs/_Mob_Roster.md)

| ID | Health | Armour | Damage | Speed | Radius |
| --- | --- | --- | --- | --- | --- |
| [E_Bramble_Stalker](../03_Entities/Mobs/Minor_Fauna/E_Bramble_Stalker/E_Bramble_Stalker.md) | 40* | — | 6* by touch | 3.4 m/s* | 0.5 m* |
| [E_Bramble_Stalker](../03_Entities/Mobs/Minor_Fauna/E_Bramble_Stalker/E_Bramble_Stalker.md), ambusher | 45* | — | 8* by touch | 5 m/s* | 0.5 m* |
| [E_Void_Slime](../03_Entities/Mobs/Minor_Fauna/E_Void_Slime/E_Void_Slime.md) | 60* | — | 6* by touch | 2.8 m/s* | 0.45 m* |
| [E_Mite](../03_Entities/Mobs/Minor_Fauna/E_Mite/E_Mite.md), Thorn Mite | 18* | — | 4* by touch | 3.5 m/s* | 0.35 m* |
| [E_Mite](../03_Entities/Mobs/Minor_Fauna/E_Mite/E_Mite.md), Cinder Mite | 40* | — | 6* by touch | 3.5 m/s* | 0.35 m* |
| [E_Mite](../03_Entities/Mobs/Minor_Fauna/E_Mite/E_Mite.md), Rime Mite | 80* | — | 8* by touch | 3.5 m/s* | 0.35 m* |
| [E_Shellback](../03_Entities/Mobs/Minor_Fauna/E_Shellback/E_Shellback.md), Barkback | 180* | 8* | 14* by touch | 2.2 m/s* | 0.9 m* |
| [E_Shellback](../03_Entities/Mobs/Minor_Fauna/E_Shellback/E_Shellback.md), Slagback | 320* | 12* | 18* by touch | 2.2 m/s* | 0.9 m* |
| [E_Shellback](../03_Entities/Mobs/Minor_Fauna/E_Shellback/E_Shellback.md), Geodeback | 460* | 16* | 22* by touch | 2.2 m/s* | 0.9 m* |
| [E_Shellback](../03_Entities/Mobs/Minor_Fauna/E_Shellback/E_Shellback.md), Rimeback | 620* | 20* | 26* by touch | 2.2 m/s* | 0.9 m* |
| [E_Spitter](../03_Entities/Mobs/Minor_Fauna/E_Spitter/E_Spitter.md), Thornspitter | 30* | — | 8*, shot | 3 m/s* | 0.45 m* |
| [E_Spitter](../03_Entities/Mobs/Minor_Fauna/E_Spitter/E_Spitter.md), Ashspitter | 50* | — | 10*, shot | 3 m/s* | 0.45 m* |
| [E_Spitter](../03_Entities/Mobs/Minor_Fauna/E_Spitter/E_Spitter.md), Shardspitter | 70* | — | 12*, shot | 3 m/s* | 0.45 m* |
| [E_Spitter](../03_Entities/Mobs/Minor_Fauna/E_Spitter/E_Spitter.md), Hailspitter | 90* | — | 14*, shot | 3 m/s* | 0.45 m* |
| [E_Fire_Salamander](../03_Entities/Mobs/Elemental_Beasts/E_Fire_Salamander/E_Fire_Salamander.md) | 180* | 4* | 14* | 3.2 m/s* | 0.6 m* |
| [E_Frost_Wraith](../03_Entities/Mobs/Elemental_Beasts/E_Frost_Wraith/E_Frost_Wraith.md) | 320* | 6* | 20* | 5 m/s* | 0.5 m* |
| [E_Verdant_Elder](../03_Entities/Mobs/Apex_Guardians/E_Verdant_Elder/E_Verdant_Elder.md) | 1,200* | 4* | [Guardian Attacks](#guardian-attacks) | 2.8 m/s* | By its model |
| [E_Pyroclastic_Apex](../03_Entities/Mobs/Apex_Guardians/E_Pyroclastic_Apex/E_Pyroclastic_Apex.md) | 2,400* | 6* | [Guardian Attacks](#guardian-attacks) | 3 m/s* | By its model |
| [E_Astral_Sovereign](../03_Entities/Mobs/Apex_Guardians/E_Astral_Sovereign/E_Astral_Sovereign.md) | 3,600* | 8* | [Guardian Attacks](#guardian-attacks) | 3.4 m/s* | By its model |
| [E_Frost_Wyrm](../03_Entities/Mobs/Apex_Guardians/E_Frost_Wyrm/E_Frost_Wyrm.md) | 5,000* | 10* | [Guardian Attacks](#guardian-attacks) | 3.8 m/s* | By its model |

Shellbacks, Elemental Beasts and Apex Guardians are big ([M_Hit_Rules](../02_Systems/Combat/M_Hit_Rules.md)). The horde always walks at the nearest player or rig; an ambusher is woken by harvesting; a Fire Salamander notices players within 15 m*, a Frost Wraith within 14 m*; guardians: [Apex Guardians](#apex-guardians). Health of the later realms was raised with the weapons of their tiers in mind: the Base Damage of a tier's best stock kills a mite of its realm in about two hits.

The mobs of a wave are slower than a walking player ([Movement › Walk](Movement.md#walk)), so the horde catches only who stops or gets cut off. The ambusher is faster on purpose.

| Parameter | Value | Notes |
| --- | --- | --- |
| Radius of a player | 0.4 m |  |
| Touch interval | 1 s* | The same mob hurts the same player or rig again only after it |
| A spitter keeps a distance of | 7–10 m* |  |

### Mob Attacks

Elemental Beasts and spitters; the other Minor Fauna hurt by touch.

| ID | Attacks from | Warning | Recovery | Notes |
| --- | --- | --- | --- | --- |
| [E_Fire_Salamander](../03_Entities/Mobs/Elemental_Beasts/E_Fire_Salamander/E_Fire_Salamander.md) | 11 m* | 0.8 s* | 1.4 s* | Projectile 7 m/s* |
| [E_Frost_Wraith](../03_Entities/Mobs/Elemental_Beasts/E_Frost_Wraith/E_Frost_Wraith.md) | 4 m* | 0.75 s* | 1.2 s* | Dash of 3 m* |
| [E_Spitter](../03_Entities/Mobs/Minor_Fauna/E_Spitter/E_Spitter.md) | 10 m* | 0.7 s* | 2.5 s* | Projectile 6 m/s* |

### Mob Drops

| ID | Main drop | Extra drop |
| --- | --- | --- |
| [E_Bramble_Stalker](../03_Entities/Mobs/Minor_Fauna/E_Bramble_Stalker/E_Bramble_Stalker.md) | Verdant Essence, 12%* | Thorned Pelt, 6%* (ambusher 35%*) |
| [E_Void_Slime](../03_Entities/Mobs/Minor_Fauna/E_Void_Slime/E_Void_Slime.md) | Void Slime Core, 8%* |  |
| [E_Mite](../03_Entities/Mobs/Minor_Fauna/E_Mite/E_Mite.md) | Verdant Essence, Salamander Ichor or Wraith Essence, by realm, 6%* |  |
| [E_Shellback](../03_Entities/Mobs/Minor_Fauna/E_Shellback/E_Shellback.md), Barkback | 1–2 Thorned Pelt* | Bark, 50%* |
| [E_Shellback](../03_Entities/Mobs/Minor_Fauna/E_Shellback/E_Shellback.md), Slagback | 1–2 Obsidian* | Brimstone, 50%* |
| [E_Shellback](../03_Entities/Mobs/Minor_Fauna/E_Shellback/E_Shellback.md), Geodeback | 1–2 Quartz* | Star Metal, 25%* |
| [E_Shellback](../03_Entities/Mobs/Minor_Fauna/E_Shellback/E_Shellback.md), Rimeback | 1–2 Glacial Ice-Ore* | Willow, 25%* |
| [E_Spitter](../03_Entities/Mobs/Minor_Fauna/E_Spitter/E_Spitter.md) | Verdant Essence, Salamander Ichor, Void Slime Core or Wraith Essence, by realm, 15%* |  |
| [E_Fire_Salamander](../03_Entities/Mobs/Elemental_Beasts/E_Fire_Salamander/E_Fire_Salamander.md) | 1–2 Salamander Ichor* |  |
| [E_Frost_Wraith](../03_Entities/Mobs/Elemental_Beasts/E_Frost_Wraith/E_Frost_Wraith.md) | 1–2 Wraith Essence* |  |

The first kill of a mob whose drop an active letter needs always drops it ([M_Mob_Spawning](../02_Systems/Exploration/M_Mob_Spawning.md)).

## Apex Guardians

Owner: [_Mob_Roster › Apex Guardians](../03_Entities/Mobs/_Mob_Roster.md#apex-guardians)

| Parameter | Value | Notes |
| --- | --- | --- |
| Extra health per player beyond the first | +60%* | Players in the realm when the guardian wakes |
| Wakes when a player is within | 14 m* | Or when it is hit |

### Guardian Phases

Speed is a multiplier of the value in [Mobs](#mobs).

| ID | Second phase from | Speed | Helpers | Third phase from | Speed | Helpers |
| --- | --- | --- | --- | --- | --- | --- |
| [E_Verdant_Elder](../03_Entities/Mobs/Apex_Guardians/E_Verdant_Elder/E_Verdant_Elder.md) | 60%* | 1.1x* | 2* | 25%* | 1.3x* | 2* |
| [E_Pyroclastic_Apex](../03_Entities/Mobs/Apex_Guardians/E_Pyroclastic_Apex/E_Pyroclastic_Apex.md) | 60%* | 1.1x* | 1* | 30%* | 1.25x* | 2* |
| [E_Astral_Sovereign](../03_Entities/Mobs/Apex_Guardians/E_Astral_Sovereign/E_Astral_Sovereign.md) | 65%* | 1.1x* | 4* | 30%* | 1.2x* | 5* |
| [E_Frost_Wyrm](../03_Entities/Mobs/Apex_Guardians/E_Frost_Wyrm/E_Frost_Wyrm.md) | 60%* | 1.15x* | 1* | 25%* | 1.3x* | 2* |

### Guardian Attacks

| ID | Attack | Size | Warning | Recovery | Damage |
| --- | --- | --- | --- | --- | --- |
| [E_Verdant_Elder](../03_Entities/Mobs/Apex_Guardians/E_Verdant_Elder/E_Verdant_Elder.md) | Ground Slam | Ring of 5 m* | 1.2 s* | 1.3 s* | 26* |
|  | Roots | 3 circles of 2.4 m* | 1.2 s* | 1.1 s* | 20* |
|  | Root Field | 6 circles of 2.4 m* | 1.2 s* | 1.1 s* | 20* |
|  | Vine Lash | Line of 14 × 2.8 m* | 1 s* | 1 s* | 24* |
| [E_Pyroclastic_Apex](../03_Entities/Mobs/Apex_Guardians/E_Pyroclastic_Apex/E_Pyroclastic_Apex.md) | Fire Breath | Line of 15 × 3.8 m* | 1.2 s* | 1.2 s* | 30* |
|  | Embers | Volley of 5* | 0.9 s* | 1.2 s* | 14* |
|  | Meteors | 5 circles of 3 m* | 1.4 s* | 1 s* | 28* |
|  | Eruption | Ring of 7 m* | 1.6 s* | 1.2 s* | 36* |
| [E_Astral_Sovereign](../03_Entities/Mobs/Apex_Guardians/E_Astral_Sovereign/E_Astral_Sovereign.md) | Star Volley | Volley of 7* | 0.9 s* | 1.1 s* | 14* |
|  | Rift | Line of 18 × 3 m* | 1 s* | 0.9 s* | 30* |
|  | Starfall | 7 circles of 2.6 m* | 1.2 s* | 1 s* | 26* |
|  | Collapse | Ring of 6.5 m* | 1.4 s* | 1 s* | 38* |
| [E_Frost_Wyrm](../03_Entities/Mobs/Apex_Guardians/E_Frost_Wyrm/E_Frost_Wyrm.md) | Tail Sweep | Ring of 5.5 m* | 1 s* | 1.1 s* | 28* |
|  | Frost Breath | Line of 16 × 5.2 m* | 1.3 s* | 1.1 s* | 32* |
|  | Icicles | 8 circles of 2.2 m* | 1.1 s* | 0.9 s* | 24* |
|  | Hail | Volley of 6* | 0.8 s* | 0.9 s* | 15* |

Rings and circles are given by radius, lines by length and width.
