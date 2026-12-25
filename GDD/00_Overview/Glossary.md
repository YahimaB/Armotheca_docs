---
id: Glossary
type: overview
status: Draft
---

# Glossary

> **Vision:** [Vision](Vision.md)

## Document Types

| Term | Definition | Canonical doc |
| --- | --- | --- |
| Feature | A player-facing capability that serves a pillar and is prioritised and scheduled. A hub that links mechanics, entities, locations and UI; it has no rules of its own. | [_Feature_List](../01_Features/_Feature_List.md) |
| System | A group of mechanics that share state; same name as its code module. | [02_Systems](../02_Systems) |
| Mechanic | One rule set the player acts through. | `M_` docs |
| Entity | A thing that exists in the world or inventory: player, mob, client, item, prop. | `E_` docs |
| Location | A place: the workshop or a realm. | [_World_Map](../04_Locations/_World_Map.md) |
| UI | A screen, HUD element, world-space display or shared widget. | [_UI_Flow](../05_UI/_UI_Flow.md) |
| Balancing sheet | The only place tunable numbers live. | [06_Balancing](../06_Balancing) |

## Game Terms

| Term | Definition | Canonical doc |
| --- | --- | --- |
| Quality | Weapon and component stat, 1–100, set during processing. | [M_Quality](../02_Systems/Crafting/M_Quality.md) |
| Quality Tier | Named band of Quality, e.g. Masterwork. | [M_Quality](../02_Systems/Crafting/M_Quality.md) |
| Base Damage | Weapon stat; a constant of the payload material. | [M_Quality](../02_Systems/Crafting/M_Quality.md) |
| Element | Non-numeric material identity of a payload, e.g. Fire. | [_Item_List](../03_Entities/Items/_Item_List.md) |
| Foundation | The component that defines the weapon category: Hilt, Short Shaft or Long Shaft. | [M_Assembly](../02_Systems/Crafting/M_Assembly.md) |
| Payload | The component that defines Base Damage and Element: Blade or Core. | [M_Assembly](../02_Systems/Crafting/M_Assembly.md) |
| Commission / Letter | An order from a client, with criteria, deadline, reward and penalty. | [M_Letter_Flow](../02_Systems/Orders/M_Letter_Flow.md) |
| Client Archetype | The faction behind a letter, which shapes its demands and stakes. | [_Client_Roster](../03_Entities/NPCs/Clients/_Client_Roster.md) |
| Workshop Tier | Shop progression level that unlocks stations, clients and doors. | [M_Workshop_Tiers](../02_Systems/Progression/M_Workshop_Tiers.md) |
| Mailbox Nexus | Where letters arrive and finished weapons leave the workshop. | [E_Mailbox_Nexus](../03_Entities/Props/Interactive/E_Mailbox_Nexus/E_Mailbox_Nexus.md) |
| Emergency Token | Currency earned from SOS letters. | [M_Currencies](../02_Systems/Progression/M_Currencies.md) |
| Threshold of Portals | The side of the workshop where the Magic Doors stand. | [L00_Workshop](../04_Locations/L00_Workshop/L00_Workshop.md) |
| Magic Door | A purchasable door in the workshop that opens onto one realm. | [E_Magic_Door](../03_Entities/Props/Interactive/E_Magic_Door/E_Magic_Door.md) |
| Anvil Island | The giant anvil floating in the void that the workshop stands on: the hall on its top, the tower on its heel, the Crucible Hall on the tip of its horn. | [L00_Workshop](../04_Locations/L00_Workshop/L00_Workshop.md) |
| Tower of Void Rooms | The round tower built into the east corner of the workshop hall that holds the doors to void rooms, level above level; also called the East Wing. | [L00_Workshop](../04_Locations/L00_Workshop/L00_Workshop.md) |
| Rune Lift | The see-through rune platform that carries players between the levels of the Tower of Void Rooms. | [L00_Workshop](../04_Locations/L00_Workshop/L00_Workshop.md) |
| Expedition | One run through an opened door. It ends when the realm is empty and the entry window has closed. | [M_Door_Lifecycle](../02_Systems/Exploration/M_Door_Lifecycle.md) |
| Expedition Member | A player who entered during the entry window; only members may re-enter afterwards. | [M_Door_Lifecycle](../02_Systems/Exploration/M_Door_Lifecycle.md) |
| Entry Window | The short period after opening during which anyone may enter a door. | [M_Door_Lifecycle](../02_Systems/Exploration/M_Door_Lifecycle.md) |
| Aether Drop-Chute | Sends items from a realm to the workshop during an expedition. | [E_Aether_Chute](../03_Entities/Props/Interactive/E_Aether_Chute/E_Aether_Chute.md) |
| Letter Guarantee | What an active letter needs appears in a realm that can provide it. | [M_Node_Spawning](../02_Systems/Exploration/M_Node_Spawning.md), [M_Mob_Spawning](../02_Systems/Exploration/M_Mob_Spawning.md) |
| Band | One of the four areas every realm has, e.g. the Deep Grounds. | [_World_Map](../04_Locations/_World_Map.md) |
| Realm Pressure | Danger level that rises while a realm is occupied. | [M_Realm_Pressure](../02_Systems/Exploration/M_Realm_Pressure.md) |
| Downed | Player state at 0 health; can be revived until bleed-out. | [M_Health_And_Downed](../02_Systems/Combat/M_Health_And_Downed.md) |
| Apex Guardian | The boss of a realm, one per realm. | [_Mob_Roster](../03_Entities/Mobs/_Mob_Roster.md#apex-guardians) |
| Primordial Catalyst | Unique Uber-Weapon ingredient dropped by an Apex Guardian. | [E_Primordial_Catalyst](../03_Entities/Items/Catalysts/E_Primordial_Catalyst/E_Primordial_Catalyst.md) |
| Uber-Weapon | The Primordial Armament; forging it wins the campaign. | [F06_Uber_Weapon](../01_Features/F06_Uber_Weapon.md) |
| Prestige | Endless mode after the campaign; its rank counts how often the Uber-Weapon was forged. | [M_Prestige](../02_Systems/Endgame/M_Prestige.md) |
| Chaos Modifier | A twist every realm opening gets in Prestige mode. | [M_Prestige](../02_Systems/Endgame/M_Prestige.md) |
| White-block build | The playable build with placeholder art that these docs are compared with. | [Implementation_Status](../../Development_Phases/Implementation_Status.md) |

## Art Terms

| Term | Definition | Canonical doc |
| --- | --- | --- |
| Soft stylised | The target look: simple sculpted shapes with clean surfaces, in physically based light. | [Style §2](../../Art_Direction/00_Basics/Style.md#2-target-look) |
| Art tier | World, Set or Hand: how chunky an asset's shape is, decided by its size and by whether hands touch it. Not a Workshop Tier and not a Quality Tier. | [Style §2](../../Art_Direction/00_Basics/Style.md#2-target-look) |
| Prompt piece | A named block of prompt text, written in capitals (`STYLE`), from which image prompts are put together. | [Prompting §3](../../Art_Direction/00_Basics/Prompting.md#3-building-a-prompt) |
