---
id: Glossary
type: overview
status: Draft
---

# Glossary

> **Vision:** [Vision](Vision.md)

The sections go from the terms that need no other term to the terms built on them. Inside a section the order is the same.

**Contents:** [Document Types](#document-types) · [Items and Inventories](#items-and-inventories) · [Movement](#movement) · [Interaction](#interaction) · [Sessions](#sessions) · [Materials](#materials) · [Stations](#stations) · [Helpers and Lines](#helpers-and-lines) · [Weapons](#weapons) · [Combat](#combat) · [The Workshop](#the-workshop) · [Expeditions](#expeditions) · [Orders](#orders) · [Progression](#progression) · [Endgame](#endgame) · [Production](#production) · [Art Terms](#art-terms)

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

## Items and Inventories

What everything else is made of and kept in. These terms need no other term of the game.

| Term | Definition | Canonical doc |
| --- | --- | --- |
| Item | Anything an inventory can hold: a material, a component, a weapon, a helper or a catalyst. | [M_Item](../02_Systems/Inventory/M_Item.md#items) |
| Unit | One piece of an item, whatever the item is: one ingot, one Blade, one pixie. Recipes and stacks count in units. | [M_Item](../02_Systems/Inventory/M_Item.md#units) |
| Inventory | A place that holds units: slots with one purpose, a slot count and an item filter. It belongs to one owner, and an owner can have several: a player has the weapon slots and the backpack, a station its input, output and fuel. Every unit is in exactly one. | [M_Inventory](../02_Systems/Inventory/M_Inventory.md#inventories) |
| Stack | A number of equal units that lie together in one slot and share one clock. | [M_Item](../02_Systems/Inventory/M_Item.md#stacks) |
| Stack size | How many units of an item one stack holds. Every item has one; with a stack size of one an item does not stack. | [M_Item](../02_Systems/Inventory/M_Item.md#stack-size) |
| Slot | The place of one stack in an inventory. The slot count is how many stacks an inventory holds. | [M_Inventory](../02_Systems/Inventory/M_Inventory.md#slots) |
| Item filter | Which items an inventory takes: by kind, by material state or by the very item. | [M_Inventory](../02_Systems/Inventory/M_Inventory.md#item-filter) |
| Scene inventory | The inventory of a scene, which is the hall, a void room or a realm: every unit that lies loose in it. It has no slots. | [M_Inventory](../02_Systems/Inventory/M_Inventory.md#the-scene-inventory) |
| Backpack | The inventory of a player for everything but the two weapons they fight with. Whatever a player takes goes into it; nothing is carried in the hands. | [M_Inventory_Player](../02_Systems/Inventory/M_Inventory_Player.md#the-backpack) |
| Weapon slot | One of the two slots for the weapons a player fights with: one for a sword, one for a wand or a staff. | [M_Inventory_Player](../02_Systems/Inventory/M_Inventory_Player.md#weapon-slots) |
| Loose stack | A unit, or several equal units together, that lie in a scene inventory. A unit that lands joins a loose stack of equal units close by. | [M_Inventory](../02_Systems/Inventory/M_Inventory.md#the-scene-inventory) |
| Storage | A place in the workshop where materials wait: a Raw Shelf, Rack, Lidded Pot, Bin or Tank. Each takes one kind of material. | [M_Material_Storage](../02_Systems/Inventory/M_Material_Storage.md#storages) |
| Vessel | A material container that is only for carrying: what a player carries a unit in that has no container of its own, and what such a unit lies in on the floor. A Ladle, a Phial or an Ember Pot. | [M_Item › Vessels](../02_Systems/Inventory/M_Item.md#vessels) |

## Movement

How a player's character moves. These terms need no other term of the game, but for the rooted state, which a hold brings ([Interaction](#interaction)).

| Term | Definition | Canonical doc |
| --- | --- | --- |
| Walk | The default way of moving: the character goes where the stick or the keys point, as the camera sees it. | [M_Walk](../02_Systems/Movement/M_Walk.md) |
| Sprint | Moving at a higher top speed for as long as a button is held. | [M_Sprint](../02_Systems/Movement/M_Sprint.md) |
| Jump | Leaving the ground once, to a fixed height. | [M_Jump](../02_Systems/Movement/M_Jump.md) |
| Roll | A quick burst in one direction, followed by a cooldown. | [M_Roll](../02_Systems/Movement/M_Roll.md) |
| Movement state | What a character is doing, as movement sees it: grounded, airborne, rolling or rooted. It decides which moves are open and whether the player can interact. | [_Movement_System › Interactions](../02_Systems/Movement/_Movement_System.md#interactions) |
| Air control | How much of its steering on the ground a character keeps in the air. | [M_Jump](../02_Systems/Movement/M_Jump.md#rules) |
| Coyote time | The short time after walking off an edge in which a press still jumps. | [M_Jump](../02_Systems/Movement/M_Jump.md#rules) |
| Jump buffer | The short time before landing in which a press is kept and jumps on landing. | [M_Jump](../02_Systems/Movement/M_Jump.md#rules) |

## Interaction

How a player uses the objects of the world. Built on the movement states.

| Term | Definition | Canonical doc |
| --- | --- | --- |
| Target | The one object an input of the player would reach right now: the best one within reach, favouring what the player faces. | [M_Targeting](../02_Systems/Interaction/M_Targeting.md#the-target) |
| Prompt | The short text on the HUD that names the target and what each input would do there. | [UI_Interaction_Prompt](../05_UI/Hud/UI_Interaction_Prompt.md) |
| Press | A short press of the interact button: it moves one unit between the target and the backpack, or is the one use of a target that holds no items. | [M_Targeting](../02_Systems/Interaction/M_Targeting.md#the-three-inputs) |
| Hold | Keeping the interact button down: the target's own job, with progress. | [M_Targeting](../02_Systems/Interaction/M_Targeting.md#the-three-inputs) |
| Options button | The button for everything a target can do besides its one use and its own job. | [M_Targeting](../02_Systems/Interaction/M_Targeting.md#options) |
| Option | One thing a target offers on the options button. It is offered only while it can be done; a target with several shows them in a list. | [M_Targeting](../02_Systems/Interaction/M_Targeting.md#options) |
| Instant interaction | An interaction that one press resolves at once. | [M_Instant_Interaction](../02_Systems/Interaction/M_Instant_Interaction.md) |
| Continuous interaction | An interaction that is held and has progress. | [M_Continuous_Interaction](../02_Systems/Interaction/M_Continuous_Interaction.md) |
| Rooted | The movement state of a player who holds at a target. | [_Movement_System › Interactions](../02_Systems/Movement/_Movement_System.md#interactions) |
| Busy | What a target is for everyone else while all its places for holding players are taken. | [M_Continuous_Interaction](../02_Systems/Interaction/M_Continuous_Interaction.md#holding-together) |

## Sessions

Who plays together. These terms need no other term of the game.

| Term | Definition | Canonical doc |
| --- | --- | --- |
| Session | One team's shared game, from hosting to the moment the host leaves. | [F07_Co_Op](../01_Features/F07_Co_Op.md#the-session) |
| Host | The player whose game the session runs in. | [F07_Co_Op](../01_Features/F07_Co_Op.md#the-session) |
| Guest | A player who joined a host's session. | [F07_Co_Op](../01_Features/F07_Co_Op.md#the-session) |
| Lobby | Where the players of a session gather before the game starts. | [F07_Co_Op](../01_Features/F07_Co_Op.md#the-session) |
| Ready | What a guest says in the lobby when the game may start for them. | [F07_Co_Op](../01_Features/F07_Co_Op.md#the-session) |
| Player colour | The colour that tells a player apart from the others of their session. | [F07_Co_Op](../01_Features/F07_Co_Op.md#the-session) |
| Notice | A message over everything else that the player answers with a button: a wait that can be cancelled, or the reason something ended. | [UI_Notice](../05_UI/Popups/UI_Notice.md) |

## Materials

What a unit of material is. Built on items.

| Term | Definition | Canonical doc |
| --- | --- | --- |
| Material State | What a material is: Solid, Flame, Paste, Molten, Powder, Liquid, Essence or Vapour. | [M_Item](../02_Systems/Inventory/M_Item.md#material-states) |
| Shaped | A solid, or anything kept in a container: a paste, a powder, bound smoke. A pixie carries it. Loose smoke, which no Jar holds, is neither Shaped nor Shapeless. | [M_Item](../02_Systems/Inventory/M_Item.md#material-states) |
| Shapeless | What flows and has no container of its own: molten metal, a liquid, an essence. A nixie carries it. | [M_Item](../02_Systems/Inventory/M_Item.md#material-states) |
| Material Container | What a unit of a material that is not a solid is kept in and carried in. Two kinds: a container of its own, Pot, Sack or Jar, which the unit keeps everywhere and which makes it Shaped; and a vessel. Always there, never an item of its own. | [M_Item](../02_Systems/Inventory/M_Item.md#material-containers) |
| Material Condition | Something laid on a material, on top of its state, that leaves it the same material and that a recipe can ask for. There are four: Hot, Cold and Charged fade with time, and a material has at most one of them; Sealed stops the fading. | [M_Item_Conditions](../02_Systems/Inventory/M_Item_Conditions.md#material-conditions) |
| Clock | The time a unit has left before it fades, sets, thins out or dies. A material has one, and it runs or is held up by the inventory the unit lies in. | [M_Item_Conditions › Clocks](../02_Systems/Inventory/M_Item_Conditions.md#clocks) |
| Lump | A paste or a molten metal that has set. | [M_Item_Conditions › Mishaps](../02_Systems/Inventory/M_Item_Conditions.md#mishaps) |
| Pile | A powder that lies loose: it is out of its Sack, and it is swept up with a hold. | [M_Item_Conditions › A Pile](../02_Systems/Inventory/M_Item_Conditions.md#a-pile) |
| Burst | What Blasting Powder does when it is dropped or lies beside a fire: nothing is left of it, and the loose units around it are thrown back. | [M_Item_Conditions › A Burst](../02_Systems/Inventory/M_Item_Conditions.md#a-burst) |
| Ember | The one piece of Flame that is carried: taken from a fire that burns, kept in an Ember Pot, and dead when its clock runs out. | [M_Item › Flame](../02_Systems/Inventory/M_Item.md#flame) |
| Raw | A material that comes from a realm: no station makes it. | [_Item_List](../03_Entities/Items/_Item_List.md#raw-materials) |
| Essence core | What a mob drops: a solid raw with an essence inside it. The Essence Extractor draws the essence out. | [_Item_List](../03_Entities/Items/_Item_List.md#raw-materials) |
| Essence | A state, and the four materials in it: what is drawn out of an essence core, thinner than a liquid and heavier than a gas. It goes into Cores, draughts and the concentrate. | [M_Item](../02_Systems/Inventory/M_Item.md#material-states) |
| Essence Concentrate | The liquid the Essence Alembic boils an essence down to. | [_Item_List](../03_Entities/Items/_Item_List.md#materials) |
| Holder | Cut: what an essence sat in while it was never loose. An essence core is a plain solid now, and an essence is carried in a Phial or by a nixie. | [M_Item › Vessels](../02_Systems/Inventory/M_Item.md#vessels) |

## Stations

What works materials. Built on materials and inventories.

| Term | Definition | Canonical doc |
| --- | --- | --- |
| Station | A prop that works materials. One of four kinds: Maker, Mixer, Stand or Circle. | [M_Material_Processing](../02_Systems/Processing/M_Material_Processing.md#station-kinds) |
| Work (of a station) | One thing a station can make. A station with several works is set to one. A new work is one that a station learns in a later tier, by a research of its own. | [M_Material_Processing](../02_Systems/Processing/M_Material_Processing.md#works) |
| Recipe | What a work takes, gives and leaves over, in whole units. | [M_Material_Processing](../02_Systems/Processing/M_Material_Processing.md#recipes) |
| Job | One run of a work. It uses its units up as it begins. | [M_Material_Processing](../02_Systems/Processing/M_Material_Processing.md#a-job) |
| Works alone | Said of a station that begins its jobs by itself. The others want hands: a player holds. | [M_Material_Processing](../02_Systems/Processing/M_Material_Processing.md#alone-or-by-hand) |
| Building floor | The grid of cells on which the team sets up its stations and storages. | [M_Station_Building](../02_Systems/Building/M_Station_Building.md#the-grid) |
| Rearranging | The state in which a player moves and takes down what stands on the building floor, in place of using it. | [M_Station_Building](../02_Systems/Building/M_Station_Building.md#rearranging) |
| Neighbours | Two stations or storages whose cells share an edge. | [M_Station_Building](../02_Systems/Building/M_Station_Building.md#neighbours) |
| Operation | One thing a station can do to a material, e.g. Smelt or Distil. | [Operation_Pool](Operation_Pool.md) |
| Input | The inventory of a station where units wait for its next jobs: one slot for each ingredient. | [M_Material_Processing](../02_Systems/Processing/M_Material_Processing.md#what-a-station-holds) |
| Output | The inventory of a station where its products lie. No clock runs there. | [M_Material_Processing](../02_Systems/Processing/M_Material_Processing.md#product) |
| Fuel | The inventory of a station with a hearth, for Charcoal and an ember. | [M_Material_Processing](../02_Systems/Processing/M_Material_Processing.md#what-a-station-holds) |
| Perch | A place on an output of a station or on a storage where one pixie or nixie sits. Until 2026-12-29 this was called an output slot. | [M_Material_Transport](../02_Systems/Transport/M_Material_Transport.md#perches) |
| Leftover | What a station leaves over besides its product, and another station takes: Smoke, Slag, Taint. | [M_Material_Processing](../02_Systems/Processing/M_Material_Processing.md#leftovers) |
| Leftover tray | A small tray beside a station that holds its Slag or Taint. A target of its own that a player only takes from; full, it stops the station. | [M_Material_Processing](../02_Systems/Processing/M_Material_Processing.md#leftovers) |
| Hearth | The fire of a station that burns Charcoal on the side. It burns, glows for a while when it runs empty, and is dark after that. | [M_Material_Processing](../02_Systems/Processing/M_Material_Processing.md#fires) |
| Stock | What a component is made from: a blade metal, an essence or a timber. It sets one constant of the weapon. A Turned Shaft has one too. | [M_Quality](../02_Systems/Crafting/M_Quality.md#stocks) |
| Component | One of the two parts of a weapon: a Blade, Hilt, Short Shaft, Long Shaft or Core. Made at a station in a few strikes; modifiers are worked into it there. | [M_Material_Processing](../02_Systems/Processing/M_Material_Processing.md#components) |

## Helpers and Lines

What works a station or moves a material without a player. Built on stations.

| Term | Definition | Canonical doc |
| --- | --- | --- |
| Helper | An imp, a pixie or a nixie: a small spirit that does the work of a player. An item until it is set onto a station or a storage. | [M_Helpers](../02_Systems/Transport/M_Helpers.md) |
| Helpers mode | The state in which a player sets helpers, takes them off and lays their lines. It begins in the building menu. | [M_Helpers](../02_Systems/Transport/M_Helpers.md#the-helpers-mode) |
| Imp | A helper that works a station that wants hands: a spirit bound into a Forged Head. What it makes is Standard. Until 2026-12-29 the word meant a walking carrier. | [M_Material_Processing](../02_Systems/Processing/M_Material_Processing.md#imps) |
| Pixie | A helper that sits on an output and sends what lies there along its line to one target, as wisps. It carries what is Shaped. | [M_Material_Transport](../02_Systems/Transport/M_Material_Transport.md#pixies) |
| Nixie | A helper that sits on an output and sends what lies there along its line to one target, as a stream. It carries what is Shapeless, and is made from a pixie. | [M_Material_Transport](../02_Systems/Transport/M_Material_Transport.md#nixies) |
| Line | The straight way from the output a pixie or a nixie sits on to its one target. | [M_Material_Transport](../02_Systems/Transport/M_Material_Transport.md#lines) |
| Wisp | What a pixie sends: it takes one unit along the line, puts it into the target and vanishes. | [M_Material_Transport](../02_Systems/Transport/M_Material_Transport.md#wisps) |
| Stream | What a nixie sends: a flow of something Shapeless along the line into the target. It pours without a pause between units. | [M_Material_Transport](../02_Systems/Transport/M_Material_Transport.md#the-stream) |
| Helper tier | How good a helper is, 1 to 3: an imp of a higher tier works faster, a pixie or a nixie sends more in a minute, reaches farther and flies higher. Not a tier of the technology tree. | [M_Helpers](../02_Systems/Transport/M_Helpers.md#tiers) |
| Merging | Making one helper of the next tier out of two equal ones, at the Spirit Stand. | [M_Helpers](../02_Systems/Transport/M_Helpers.md#making-and-merging) |
| Cargo | The inventory of a pixie or a nixie that sits on a perch: one slot for the unit that is on its way. | [M_Material_Transport](../02_Systems/Transport/M_Material_Transport.md#what-is-sent-and-when) |
| Bound Tool | Cut: the helper that worked a station. The imp took its place. | [M_Material_Processing](../02_Systems/Processing/M_Material_Processing.md#imps) |
| Channel | Set aside: a link that poured molten metal into the station next door. A nixie carries molten metal now. | [M_Material_Transport](../02_Systems/Transport/M_Material_Transport.md#open-questions) |

## Weapons

What the chains end in. Built on components and materials.

| Term | Definition | Canonical doc |
| --- | --- | --- |
| Foundation | The component that defines the weapon category: Hilt, Short Shaft or Long Shaft. Its timber sets how long treatments last. | [M_Assembly](../02_Systems/Crafting/M_Assembly.md) |
| Payload | The component that defines Base Damage, by its metal or essence: Blade or Core. | [M_Assembly](../02_Systems/Crafting/M_Assembly.md) |
| Quality | Weapon and component stat, 1–100, set by the strikes a component is made in. | [M_Quality](../02_Systems/Crafting/M_Quality.md) |
| Strike | One beat in the making of a component: letting go of the hold at the right moment. Perfect, Good, Off-beat, or Plain when the player just keeps holding. | [M_Processing_Mini_Game](../02_Systems/Processing/M_Processing_Mini_Game.md) |
| Quality Tier | Named band of Quality, e.g. Masterwork. | [M_Quality](../02_Systems/Crafting/M_Quality.md) |
| Base Damage | Weapon stat; a constant of the payload's metal or essence. | [M_Quality](../02_Systems/Crafting/M_Quality.md) |
| Modifier | Something a weapon carries that changes how it fights, made from materials. At most one per group. | [M_Weapon_Modifiers](../02_Systems/Crafting/M_Weapon_Modifiers.md) |
| Modifier Group | Basic, Shape, Element or Action. The last two take effect on a hit. | [M_Weapon_Modifiers](../02_Systems/Crafting/M_Weapon_Modifiers.md) |
| Treatment | An Element or an Action modifier: it fades after a few expeditions and is put on again. | [M_Weapon_Modifiers](../02_Systems/Crafting/M_Weapon_Modifiers.md) |
| Strength (of a modifier) | The one value of a treatment that a forecast halves or raises. | [Combat › Weapon Modifiers](../06_Balancing/Combat.md#weapon-modifiers) |

## Combat

How a weapon fights. Built on weapons.

| Term | Definition | Canonical doc |
| --- | --- | --- |
| Automatic Attack | In a realm every weapon in a weapon slot attacks by itself; there is no attack button. | [M_Auto_Attack](../02_Systems/Combat/M_Auto_Attack.md) |
| Element | One of six (Physical, Fire, Frost, Lightning, Arcane, Holy). A weapon gets it from an On-hit Element modifier, not from its material. | [M_Element_Effects](../02_Systems/Combat/M_Element_Effects.md) |
| Status | What a hit leaves on the target because of the weapon's Element, e.g. Burn for Fire. | [M_Element_Effects](../02_Systems/Combat/M_Element_Effects.md) |
| Armour | A flat amount taken off every hit on an armoured mob. | [M_Hit_Rules](../02_Systems/Combat/M_Hit_Rules.md) |
| Big enemy | An Elemental Beast, an Apex Guardian or a shellback: never pushed, and what Slayer is for. | [M_Hit_Rules](../02_Systems/Combat/M_Hit_Rules.md) |
| Downed | Player state at 0 health; can be revived until bleed-out. | [M_Health_And_Downed](../02_Systems/Combat/M_Health_And_Downed.md) |

## The Workshop

The places of the team's home.

| Term | Definition | Canonical doc |
| --- | --- | --- |
| Anvil Island | The giant anvil floating in the void that the workshop stands on: the hall on its top, the tower on its heel, the Crucible Hall on the tip of its horn. | [L00_Workshop](../04_Locations/L00_Workshop/L00_Workshop.md) |
| Threshold of Portals | The side of the workshop where the Magic Doors stand. | [L00_Workshop](../04_Locations/L00_Workshop/L00_Workshop.md) |
| Magic Door | A purchasable door in the workshop that opens onto one realm. | [E_Magic_Door](../03_Entities/Props/Interactive/E_Magic_Door/E_Magic_Door.md) |
| Tower of Void Rooms | The round tower built into the east corner of the workshop hall that holds the doors to void rooms, level above level; also called the East Wing. | [L00_Workshop](../04_Locations/L00_Workshop/L00_Workshop.md) |
| Rune Lift | The see-through rune platform that carries players between the levels of the Tower of Void Rooms. | [L00_Workshop](../04_Locations/L00_Workshop/L00_Workshop.md) |
| Armoury | Where the team researches: the lectern with the technology tree, and a rack for each tier where pattern weapons hang for good. | [M_Research](../02_Systems/Progression/M_Research.md#the-armoury) |
| Void Merchant | The stall where the team's gold becomes raws, parts, helpers and a larger backpack. | [M_Void_Merchant](../02_Systems/Progression/M_Void_Merchant.md) |
| Mailbox Nexus | Where letters arrive, are read on the board, and finished weapons leave the workshop. | [E_Mailbox_Nexus](../03_Entities/Props/Interactive/E_Mailbox_Nexus/E_Mailbox_Nexus.md) |

## Expeditions

A run into a realm. Built on the workshop, weapons and combat.

| Term | Definition | Canonical doc |
| --- | --- | --- |
| Expedition | One run through an opened door. It ends when the realm is empty and the entry window has closed. | [M_Door_Lifecycle](../02_Systems/Exploration/M_Door_Lifecycle.md) |
| Expedition Member | A player who entered during the entry window; only members may re-enter afterwards. | [M_Door_Lifecycle](../02_Systems/Exploration/M_Door_Lifecycle.md) |
| Entry Window | The short period after opening during which anyone may enter a door. | [M_Door_Lifecycle](../02_Systems/Exploration/M_Door_Lifecycle.md) |
| Band | One of the four areas every realm has, e.g. the Deep Grounds. | [_World_Map](../04_Locations/_World_Map.md) |
| Realm Camera | The high, fixed camera used inside realms; the workshop keeps third person. | [M_Realm_Camera](../02_Systems/Exploration/M_Realm_Camera.md) |
| Horde | The Minor Fauna that close in on the players of a realm from every side. | [M_Mob_Spawning](../02_Systems/Exploration/M_Mob_Spawning.md) |
| Wave | One arrival of horde mobs in a ring around a player, off screen. | [M_Mob_Spawning](../02_Systems/Exploration/M_Mob_Spawning.md) |
| Realm Pressure | Danger level that rises while a realm is occupied. | [M_Realm_Pressure](../02_Systems/Exploration/M_Realm_Pressure.md) |
| Forecast | What a Magic Door shows about its horde: the treatments it is hardened against and weak to. | [M_Horde_Forecast](../02_Systems/Exploration/M_Horde_Forecast.md) |
| Apex Guardian | The boss of a realm, one per realm. | [_Mob_Roster](../03_Entities/Mobs/_Mob_Roster.md#apex-guardians) |
| Aether Drop-Chute | Sends items from a realm to the workshop during an expedition. | [E_Aether_Chute](../03_Entities/Props/Interactive/E_Aether_Chute/E_Aether_Chute.md) |
| Rig | A device a player plants in a realm that sends raws home until the horde overruns it. | [M_Harvest_Rigs](../02_Systems/Exploration/M_Harvest_Rigs.md) |

## Orders

What clients ask for. Built on weapons.

| Term | Definition | Canonical doc |
| --- | --- | --- |
| Client | A faction that writes letters. It decides what they ask for, how long they wait, what they pay and what a failure costs. Until 2026-12-31 it was called a client archetype. | [_Client_Roster](../03_Entities/NPCs/Clients/_Client_Roster.md) |
| Letter / Commission | An order from a client, with criteria, a deadline and pay. It stands on the board and is no item. | [M_Letter_Flow](../02_Systems/Orders/M_Letter_Flow.md) |
| Criterion | One thing a letter asks of a weapon: its kind, its Quality tier, a modifier, a material. | [M_Commission_Criteria](../02_Systems/Orders/M_Commission_Criteria.md) |
| Piece | One of the weapons that a letter asks for. | [M_Letter_Flow](../02_Systems/Orders/M_Letter_Flow.md#several-pieces) |
| Missed letter | One whose deadline passed before all its pieces arrived. | [M_Letter_Flow](../02_Systems/Orders/M_Letter_Flow.md#a-missed-letter) |
| Rejected weapon | One that was sent and does not fit its letter. It stays in the backpack. Not the raw of Scrap that the Slime Vat takes. | [M_Letter_Flow](../02_Systems/Orders/M_Letter_Flow.md#sending-a-weapon) |
| Letter Guarantee | What a letter on the board needs appears in a realm that can give it. | [M_Node_Spawning](../02_Systems/Exploration/M_Node_Spawning.md), [M_Mob_Spawning](../02_Systems/Exploration/M_Mob_Spawning.md) |

## Progression

How the team grows. Built on stations, weapons and orders.

| Term | Definition | Canonical doc |
| --- | --- | --- |
| Treasury | The gold and the reputation of the team. There is one, and it belongs to everybody. | [M_Currencies](../02_Systems/Progression/M_Currencies.md) |
| Reputation | How well the team is known. It is never spent, and decides which clients write. | [M_Currencies](../02_Systems/Progression/M_Currencies.md) |
| Emergency Token | A currency earned from the SOS Dispatch, for instant help in the workshop. Not in the game yet. | [M_Currencies](../02_Systems/Progression/M_Currencies.md#waits-for-later-steps) |
| Technology Tree | The eight tiers of stations and modifiers the team researches. | [M_Research](../02_Systems/Progression/M_Research.md) |
| Tier | A level of the technology tree, I to VIII. Not a Quality Tier and not a helper tier. | [M_Research](../02_Systems/Progression/M_Research.md) |
| Open, reached, complete tier | The team can pay for the tier's research; has done one of them; has done all of them. | [M_Research](../02_Systems/Progression/M_Research.md) |
| Research | Unlocking one station, one new work or one modifier, paid with pattern weapons. The team works for one at a time. | [M_Research](../02_Systems/Progression/M_Research.md#what-a-research-unlocks) |
| Pattern Weapon | A weapon that pays for a research: any sword at first, later one with a modifier of the tier before. | [M_Research](../02_Systems/Progression/M_Research.md#pattern-weapons) |
| Point | What a research costs and a pattern weapon pays, more the better it is made. | [M_Research](../02_Systems/Progression/M_Research.md#pattern-weapons) |
| Goods | What the Void Merchant sells. New goods come at a fixed interval. | [M_Void_Merchant](../02_Systems/Progression/M_Void_Merchant.md#the-goods) |
| Bundle | The units of a raw that are sold together. | [M_Void_Merchant](../02_Systems/Progression/M_Void_Merchant.md#the-goods) |
| Saved workshop | A workshop that goes on where the team left it. It lies on the host's machine, in one of a few places. | [M_Workshop_Save](../02_Systems/Progression/M_Workshop_Save.md) |
| Workshop Tier | Cut: the three shop levels that unlocked stations, clients and doors. Replaced by the technology tree. | [M_Workshop_Tiers](../02_Systems/Progression/M_Workshop_Tiers.md) |

## Endgame

What the campaign ends in. Built on everything above.

| Term | Definition | Canonical doc |
| --- | --- | --- |
| Primordial Catalyst | Unique Uber-Weapon ingredient dropped by an Apex Guardian. | [E_Primordial_Catalyst](../03_Entities/Items/Catalysts/E_Primordial_Catalyst/E_Primordial_Catalyst.md) |
| Uber-Weapon | The Primordial Armament; forging it wins the campaign. | [F06_Uber_Weapon](../01_Features/F06_Uber_Weapon.md) |
| Prestige | Endless mode after the campaign; its rank counts how often the Uber-Weapon was forged. | [M_Prestige](../02_Systems/Endgame/M_Prestige.md) |
| Chaos Modifier | A twist every realm opening gets in Prestige mode. | [M_Prestige](../02_Systems/Endgame/M_Prestige.md) |

## Production

Terms about the making of the game, not about the game.

| Term | Definition | Canonical doc |
| --- | --- | --- |
| White-block build | The playable build with placeholder art that these docs are compared with. | [Implementation_Status](../../Development_Phases/Implementation_Status.md) |

## Art Terms

| Term | Definition | Canonical doc |
| --- | --- | --- |
| Soft stylised | The target look: simple sculpted shapes with clean surfaces, in physically based light. | [Style §2](../../Art_Direction/00_Basics/Style.md#2-target-look) |
| Art tier | World, Set or Hand: how chunky an asset's shape is, decided by its size and by whether hands touch it. Not a tier of the technology tree and not a Quality Tier. | [Style §2](../../Art_Direction/00_Basics/Style.md#2-target-look) |
| Prompt piece | A named block of prompt text, written in capitals (`STYLE`), from which image prompts are put together. | [Prompting §3](../../Art_Direction/00_Basics/Prompting.md#3-building-a-prompt) |
