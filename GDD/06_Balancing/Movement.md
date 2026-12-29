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
| Acceleration | 45 m/s²* |  |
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
| Cooldown | 0.6 s* |  |

The invulnerability window is not back: [M_Roll › Waits for Later Steps](../02_Systems/Movement/M_Roll.md#waits-for-later-steps).

## Camera

Owner: none yet ([_Movement_System › Open Questions](../02_Systems/Movement/_Movement_System.md#open-questions)). The values are those of the build.

| Parameter | Value | Notes |
| --- | --- | --- |
| Distance behind the player | 5.5 m* |  |
| Height of the point it looks at | 1.6 m* | Above the player's feet |
| Lowest pitch | -20°* | Looking up from below |
| Highest pitch | 65°* | Looking down |
| Mouse look | 0.12° per pixel* | Before the look sensitivity of the settings |
| Stick look | 130°/s* | At a full stick, before the look sensitivity |
