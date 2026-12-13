---
id: Combat
type: balancing
system: Combat
status: Draft
---

# Combat Balancing

> **System:** [_Combat_System](../02_Systems/Combat/_Combat_System.md)

Values marked `*` are initial values not yet validated by playtest.

## Sword Swing

Owner: [M_Sword_Swing](../02_Systems/Combat/M_Sword_Swing.md)

| Parameter | Value | Notes |
| --- | --- | --- |
| Chain length | 2 swings |  |
| Windup / active / recovery | 0.10 s / 0.12 s / 0.25 s* |  |
| Arc angle / reach | 120° / 1.8 m* |  |
| Chain input window | last 50% of a swing* |  |
| Knockback | 0.5 m push, 0.35 s stagger* | Small mobs only |

## Magic Orb

Owner: [M_Magic_Orb](../02_Systems/Combat/M_Magic_Orb.md)

| Parameter | Value | Notes |
| --- | --- | --- |
| Cast time | 0.15 s* |  |
| Cooldown between orbs | 0.6 s* |  |
| Orb speed / max range | 14 m/s / 12 m* |  |
| Aim assist cone | 15°* |  |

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

| ID | Health | Attack damage | Speed | Notices players within |
| --- | --- | --- | --- | --- |
| [E_Bramble_Stalker](../03_Entities/Mobs/Minor_Fauna/E_Bramble_Stalker/E_Bramble_Stalker.md) | 60* | 12* | 4.6 m/s* | 13 m* |
| [E_Bramble_Stalker](../03_Entities/Mobs/Minor_Fauna/E_Bramble_Stalker/E_Bramble_Stalker.md), ambusher | 45* | 12* | 5 m/s* | Woken by harvesting |
| [E_Void_Slime](../03_Entities/Mobs/Minor_Fauna/E_Void_Slime/E_Void_Slime.md) | 40* | 8* | 3.6 m/s* | 14 m* |
| [E_Fire_Salamander](../03_Entities/Mobs/Elemental_Beasts/E_Fire_Salamander/E_Fire_Salamander.md) | 130* | 14* | 3.2 m/s* | 15 m* |
| [E_Frost_Wraith](../03_Entities/Mobs/Elemental_Beasts/E_Frost_Wraith/E_Frost_Wraith.md) | 170* | 20* | 5 m/s* | 14 m* |
| [E_Verdant_Elder](../03_Entities/Mobs/Apex_Guardians/E_Verdant_Elder/E_Verdant_Elder.md) | 900* | 20–26* | 2.8 m/s* | [Apex Guardians](#apex-guardians) |
| [E_Pyroclastic_Apex](../03_Entities/Mobs/Apex_Guardians/E_Pyroclastic_Apex/E_Pyroclastic_Apex.md) | 1,300* | 14–36* | 3 m/s* | [Apex Guardians](#apex-guardians) |
| [E_Astral_Sovereign](../03_Entities/Mobs/Apex_Guardians/E_Astral_Sovereign/E_Astral_Sovereign.md) | 1,700* | 14–38* | 3.4 m/s* | [Apex Guardians](#apex-guardians) |
| [E_Frost_Wyrm](../03_Entities/Mobs/Apex_Guardians/E_Frost_Wyrm/E_Frost_Wyrm.md) | 1,800* | 15–32* | 3.8 m/s* | [Apex Guardians](#apex-guardians) |

### Mob Attacks

| ID | Attacks from | Warning | Recovery | Notes |
| --- | --- | --- | --- | --- |
| [E_Bramble_Stalker](../03_Entities/Mobs/Minor_Fauna/E_Bramble_Stalker/E_Bramble_Stalker.md) | 2.8 m* | 0.6 s* | 0.9 s* | Lunge of 1.4 m* |
| [E_Void_Slime](../03_Entities/Mobs/Minor_Fauna/E_Void_Slime/E_Void_Slime.md) | 2.2 m* | 0.7 s* | 1.1 s* | Hop of 1.6 m* |
| [E_Fire_Salamander](../03_Entities/Mobs/Elemental_Beasts/E_Fire_Salamander/E_Fire_Salamander.md) | 11 m* | 0.8 s* | 1.4 s* | Projectile 7 m/s* |
| [E_Frost_Wraith](../03_Entities/Mobs/Elemental_Beasts/E_Frost_Wraith/E_Frost_Wraith.md) | 4 m* | 0.75 s* | 1.2 s* | Dash of 3 m* |

### Mob Drops

| ID | Main drop | Extra drop |
| --- | --- | --- |
| [E_Bramble_Stalker](../03_Entities/Mobs/Minor_Fauna/E_Bramble_Stalker/E_Bramble_Stalker.md) | 1 Verdant Essence* | Thorned Pelt, 50%* (ambusher 35%*) |
| [E_Void_Slime](../03_Entities/Mobs/Minor_Fauna/E_Void_Slime/E_Void_Slime.md) | 1 Void Slime Core* |  |
| [E_Fire_Salamander](../03_Entities/Mobs/Elemental_Beasts/E_Fire_Salamander/E_Fire_Salamander.md) | 1–2 Salamander Ichor* |  |
| [E_Frost_Wraith](../03_Entities/Mobs/Elemental_Beasts/E_Frost_Wraith/E_Frost_Wraith.md) | 1–2 Wraith Essence* |  |

## Apex Guardians

Owner: [_Mob_Roster › Apex Guardians](../03_Entities/Mobs/_Mob_Roster.md#apex-guardians)

| Parameter | Value | Notes |
| --- | --- | --- |
| Extra health per player beyond the first | +60%* | Players in the realm when the guardian wakes |
| Wakes when a player is within | 14 m* | Or when it is hit |
| Second and third phase start at | 60–65% and 25–30% health* | Per guardian |
| Warning before an attack lands | 0.8–1.6 s* | The marked ground is exactly what is hit |
