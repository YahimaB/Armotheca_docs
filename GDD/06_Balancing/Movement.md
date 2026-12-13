---
id: Movement
type: balancing
system: Movement
status: Draft
---

# Movement Balancing

> **System:** [_Movement_System](../02_Systems/Movement/_Movement_System.md)

Values marked `*` are initial values not yet validated by playtest.

## Walk

Owner: [M_Walk](../02_Systems/Movement/M_Walk.md)

| Parameter | Value | Notes |
| --- | --- | --- |
| Walk speed | 4.0 m/s* |  |
| Carrying multiplier | 0.85x* | Applies to walk and sprint |
| Acceleration | 45 m/s²* | Applies to walk and sprint |
| Turn speed | 900°/s* |  |

## Sprint

Owner: [M_Sprint](../02_Systems/Movement/M_Sprint.md)

| Parameter | Value | Notes |
| --- | --- | --- |
| Sprint speed | 6.5 m/s* |  |

## Jump

Owner: [M_Jump](../02_Systems/Movement/M_Jump.md)

| Parameter | Value | Notes |
| --- | --- | --- |
| Jump height | 1.2 m* |  |
| Gravity | 22 m/s²* |  |
| Air control | 40%* | Share of the ground acceleration |
| Coyote time | 0.12 s* |  |
| Jump buffer | 0.12 s* |  |

## Roll

Owner: [M_Roll](../02_Systems/Movement/M_Roll.md)

| Parameter | Value | Notes |
| --- | --- | --- |
| Roll distance | 3.5 m* |  |
| Roll duration | 0.45 s* |  |
| Invulnerability window | first 0.25 s* |  |
| Cooldown | 0.6 s* |  |
