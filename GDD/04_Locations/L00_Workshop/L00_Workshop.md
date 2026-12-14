---
id: L00_Workshop
type: location
unlock: Start of the game
status: Draft
---

# The Workshop (Armotheca Pocket Realm)

> **World:** [_World_Map](../_World_Map.md) · **Technical:** [_Progression_Module › Technical Specifications](../../../Technical_Design/Progression/_Progression_Module.md#technical-specifications)

## Purpose in Progression

The home base. Every session starts and ends here, and it grows with each workshop tier ([M_Workshop_Tiers](../../02_Systems/Progression/M_Workshop_Tiers.md)), from a humble stone-and-timber basement to a luminous Astral Forge suspended in starlight.

## Layout

| Room | Where | What stands there |
| --- | --- | --- |
| **Workshop Hall** | Centre | The [E_Assembly_Bench](../../03_Entities/Props/Workstations/E_Assembly_Bench/E_Assembly_Bench.md) in the middle, the metal stations on the east side, the wood and essence stations on the west side ([_Prop_List](../../03_Entities/Props/_Prop_List.md)). Also storage, the upgrade ledger, the catalyst pedestal, the Weapon Rack, the Void Bin and the Training Dummy ([_Prop_List › Gaps](../../03_Entities/Props/_Prop_List.md#gaps)). |
| **Mailbox Nexus** | South wall | [E_Mailbox_Nexus](../../03_Entities/Props/Interactive/E_Mailbox_Nexus/E_Mailbox_Nexus.md) |
| **Merchant's corner** | South wall, east side | [E_Void_Merchant](../../03_Entities/Props/Interactive/E_Void_Merchant/E_Void_Merchant.md) |
| **Threshold of Portals** | North wall | One [E_Magic_Door](../../03_Entities/Props/Interactive/E_Magic_Door/E_Magic_Door.md) per realm, each with a receiving basket beside it for what the [E_Aether_Chute](../../03_Entities/Props/Interactive/E_Aether_Chute/E_Aether_Chute.md) sends |
| **East Wing** | East of the hall | More storage |
| **Crucible Hall** | West of the hall | [E_Great_Crucible](../../03_Entities/Props/Workstations/E_Great_Crucible/E_Great_Crucible.md) and the other stations of the ritual ([M_Forging_Ritual](../../02_Systems/Endgame/M_Forging_Ritual.md)) |

The East Wing and the Crucible Hall are closed until an upgrade opens them. The layout never requires jumping to reach a station.

## Player Flow

Read letters at the board → process and assemble at stations → dispatch at the Outgoing Tube; expedition players leave and return through the doors.

## Mood & Lighting

Cozy and daylit ([Modeling Guidelines §1](../../../Guidelines/Modeling_Guidelines.md#1-target-look-in-one-paragraph)). Light and colours: [Visual Style §10](../../../Guidelines/Art_Direction/Visual_Style.md#10-locations); pictures: [prompts](../../../Guidelines/Art_Direction/04_Locations/L00_Workshop_Prompts.md).

## UI

- [UI_Letter_Commission_Board](../../05_UI/World/UI_Letter_Commission_Board.md), [UI_Assembly_Bench](../../05_UI/World/UI_Assembly_Bench.md), [UI_Void_Merchant](../../05_UI/Screens/UI_Void_Merchant.md)
