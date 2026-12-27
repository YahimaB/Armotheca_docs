---
id: Combat
type: balancing
system: Combat
status: Draft
---

# Combat Balancing

> **System:** [_Combat_System](../02_Systems/Combat/_Combat_System.md)

**Contents:** [Sword Swing](#sword-swing) · [Magic Orb](#magic-orb) · [Element Effects](#element-effects) · [Health and Downed](#health-and-downed) · [Mobs](#mobs) · [Apex Guardians](#apex-guardians)

Values marked `*` are initial values not yet validated by playtest.

## Sword Swing

Owner: [M_Sword_Swing](../02_Systems/Combat/M_Sword_Swing.md)

| Parameter | Value | Notes |
| --- | --- | --- |
| Swing interval | 0.9 s* | A second sword swings half an interval later ([M_Auto_Attack](../02_Systems/Combat/M_Auto_Attack.md)) |
| Arc angle / reach | 120° / 2.2 m* |  |
| Knockback | 0.5 m push, 0.35 s stagger* | Minor Fauna only |

## Magic Orb

Owner: [M_Magic_Orb](../02_Systems/Combat/M_Magic_Orb.md)

| Parameter | Value | Notes |
| --- | --- | --- |
| Cast interval | 0.6 s* | A second wand or staff fires half an interval later ([M_Auto_Attack](../02_Systems/Combat/M_Auto_Attack.md)) |
| Orb speed / max range | 14 m/s / 12 m* |  |
| Fires at enemies within | 12 m* |  |

## Element Effects

Owner: [M_Element_Effects](../02_Systems/Combat/M_Element_Effects.md)

| Element | Status | Value | Notes |
| --- | --- | --- | --- |
| Fire | Burn | 15% of the hit's Base Damage per second for 3 s* |  |
| Arcane | Hex | Not set |  |
| Lightning | Shock | Not set |  |
| Holy | Quell | Not set |  |
| Frost | Chill | 40% slower for 2 s* | Not on Apex Guardians |
| Physical | Sunder | Not set | Needs armour, which mobs do not have yet |

Three effects were Element effects until 2026-12-27 and are On-hit Actions now. Their values stay as a starting point; the other modifiers of [M_Attack_Modifiers](../02_Systems/Combat/M_Attack_Modifiers.md) have none yet.

| On-hit Action | Value | Notes |
| --- | --- | --- |
| Impact | 1 m push* | Instead of the sword's own push; Minor Fauna only |
| Chain | Jumps to 2 enemies within 4 m for 50% of the hit's Base Damage* |  |
| Burst | 1.5 m radius, 40% of the hit's Base Damage* | The target itself is not hit twice |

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

| ID | Health | Damage | Speed | Notices players within |
| --- | --- | --- | --- | --- |
| [E_Bramble_Stalker](../03_Entities/Mobs/Minor_Fauna/E_Bramble_Stalker/E_Bramble_Stalker.md) | 40* | 6* by touch | 3.4 m/s* | Always: walks at the nearest player |
| [E_Bramble_Stalker](../03_Entities/Mobs/Minor_Fauna/E_Bramble_Stalker/E_Bramble_Stalker.md), ambusher | 45* | 8* by touch | 5 m/s* | Woken by harvesting |
| [E_Void_Slime](../03_Entities/Mobs/Minor_Fauna/E_Void_Slime/E_Void_Slime.md) | 25* | 4* by touch | 2.8 m/s* | Always: walks at the nearest player |
| [E_Fire_Salamander](../03_Entities/Mobs/Elemental_Beasts/E_Fire_Salamander/E_Fire_Salamander.md) | 130* | 14* | 3.2 m/s* | 15 m* |
| [E_Frost_Wraith](../03_Entities/Mobs/Elemental_Beasts/E_Frost_Wraith/E_Frost_Wraith.md) | 170* | 20* | 5 m/s* | 14 m* |
| [E_Verdant_Elder](../03_Entities/Mobs/Apex_Guardians/E_Verdant_Elder/E_Verdant_Elder.md) | 900* | [Guardian Attacks](#guardian-attacks) | 2.8 m/s* | [Apex Guardians](#apex-guardians) |
| [E_Pyroclastic_Apex](../03_Entities/Mobs/Apex_Guardians/E_Pyroclastic_Apex/E_Pyroclastic_Apex.md) | 1,300* | [Guardian Attacks](#guardian-attacks) | 3 m/s* | [Apex Guardians](#apex-guardians) |
| [E_Astral_Sovereign](../03_Entities/Mobs/Apex_Guardians/E_Astral_Sovereign/E_Astral_Sovereign.md) | 1,700* | [Guardian Attacks](#guardian-attacks) | 3.4 m/s* | [Apex Guardians](#apex-guardians) |
| [E_Frost_Wyrm](../03_Entities/Mobs/Apex_Guardians/E_Frost_Wyrm/E_Frost_Wyrm.md) | 1,800* | [Guardian Attacks](#guardian-attacks) | 3.8 m/s* | [Apex Guardians](#apex-guardians) |

The mobs of a wave are slower than a walking player ([Movement › Walk](Movement.md#walk)), so the horde catches only who stops or gets cut off. The ambusher is faster on purpose.

| Parameter | Value | Notes |
| --- | --- | --- |
| Touch interval | 1 s* | The same mob hurts the same player again only after it |

### Mob Attacks

Elemental Beasts only; Minor Fauna hurt by touch.

| ID | Attacks from | Warning | Recovery | Notes |
| --- | --- | --- | --- | --- |
| [E_Fire_Salamander](../03_Entities/Mobs/Elemental_Beasts/E_Fire_Salamander/E_Fire_Salamander.md) | 11 m* | 0.8 s* | 1.4 s* | Projectile 7 m/s* |
| [E_Frost_Wraith](../03_Entities/Mobs/Elemental_Beasts/E_Frost_Wraith/E_Frost_Wraith.md) | 4 m* | 0.75 s* | 1.2 s* | Dash of 3 m* |

### Mob Drops

| ID | Main drop | Extra drop |
| --- | --- | --- |
| [E_Bramble_Stalker](../03_Entities/Mobs/Minor_Fauna/E_Bramble_Stalker/E_Bramble_Stalker.md) | Verdant Essence, 12%* | Thorned Pelt, 4%* (ambusher 35%*) |
| [E_Void_Slime](../03_Entities/Mobs/Minor_Fauna/E_Void_Slime/E_Void_Slime.md) | Void Slime Core, 8%* |  |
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
