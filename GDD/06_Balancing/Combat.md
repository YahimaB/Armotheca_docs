---
id: Combat
type: balancing
system: Combat
status: Draft
---

# Combat Balancing

> **System:** [_Combat_System](../02_Systems/Combat/_Combat_System.md)

Values marked `*` are initial values not yet validated by playtest. Docs link here by table anchor and never repeat the value.

## Sword Swing

Owner: [M_Sword_Swing](../02_Systems/Combat/M_Sword_Swing.md)

| Parameter | Value | Notes |
| --- | --- | --- |
| Chain length | 2 swings |  |
| Windup / active / recovery | 0.10 s / 0.12 s / 0.25 s* |  |
| Arc angle / reach | 120° / 1.8 m* |  |
| Chain input window | last 50% of a swing* |  |
| Knockback | light* | Staggers small mobs only |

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

| ID | Health | Attack damage | Notes |
| --- | --- | --- | --- |
| [E_Bramble_Stalker](../03_Entities/Mobs/Minor_Fauna/E_Bramble_Stalker/E_Bramble_Stalker.md) | 60* | 12* | 4.6 m/s; its ambushing variant has 45 health |
| [E_Void_Slime](../03_Entities/Mobs/Minor_Fauna/E_Void_Slime/E_Void_Slime.md) | 40* | 8* | Swarms of 3–6 |
| [E_Fire_Salamander](../03_Entities/Mobs/Elemental_Beasts/E_Fire_Salamander/E_Fire_Salamander.md) | 130* | 14* | Projectile 7 m/s, range 11 m |
| [E_Frost_Wraith](../03_Entities/Mobs/Elemental_Beasts/E_Frost_Wraith/E_Frost_Wraith.md) | 170* | 20* | Dash of 3 m |
| [E_Verdant_Elder](../03_Entities/Mobs/Apex_Guardians/E_Verdant_Elder/E_Verdant_Elder.md) | 900* | 20–26* | Alone; see Apex Guardians below |
| [E_Pyroclastic_Apex](../03_Entities/Mobs/Apex_Guardians/E_Pyroclastic_Apex/E_Pyroclastic_Apex.md) | 1,300* | 14–36* | Alone; see Apex Guardians below |
| [E_Astral_Sovereign](../03_Entities/Mobs/Apex_Guardians/E_Astral_Sovereign/E_Astral_Sovereign.md) | 1,700* | 14–38* | Alone; see Apex Guardians below |
| [E_Frost_Wyrm](../03_Entities/Mobs/Apex_Guardians/E_Frost_Wyrm/E_Frost_Wyrm.md) | 1,800* | 15–32* | Alone; see Apex Guardians below |

## Apex Guardians

Owner: [_Mob_Roster › Apex Guardians](../03_Entities/Mobs/_Mob_Roster.md#apex-guardians)

| Parameter | Value | Notes |
| --- | --- | --- |
| Extra health per player beyond the first | +60%* | Players in the realm when the guardian wakes |
| Wakes when a player is within | 14 m* | Or when it is hit |
| Second and third phase start at | 60–65% and 25–30% health* | Per guardian |
| Warning before an attack lands | 0.8–1.6 s* | The marked ground is exactly what is hit |
