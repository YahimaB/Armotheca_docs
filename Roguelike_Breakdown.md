# Roguelike Breakdown

> **Design:** [Vision](GDD/00_Overview/Vision.md) · [Core Loop](GDD/00_Overview/Core_Loop.md) · **Changes so far:** [Changelog](GDD/00_Overview/Changelog.md)

A working paper. Each section describes the game as if it were finished, then lists what goes beyond the current docs and how each point was decided. All questions were answered on 2026-12-27. The decisions are not in the GDD yet; once they are, this file is removed.

> **Superseded in part on 2026-12-27**, later the same day, by the technology tree, which is in the GDD ([Changelog](GDD/00_Overview/Changelog.md)). Where the two disagree, the GDD holds:
>
> - **Crafting:** the three pipelines with one new step each (K6, K7), stations by workshop tier (K2) and slots that open with tiers (K3) gave way to [M_Research](GDD/02_Systems/Progression/M_Research.md) and [M_Resource_Processing](GDD/02_Systems/Processing/M_Resource_Processing.md).
> - **Combat:** two weapon slots, not four ([M_Inventory_Player](GDD/02_Systems/Inventory/M_Inventory_Player.md)). The payload no longer decides the effect of a hit (C1): modifiers do ([M_Weapon_Modifiers](GDD/02_Systems/Crafting/M_Weapon_Modifiers.md)). Foundation traits (C3) are dropped: a foundation's timber sets how long treatments last and nothing else. That staff and wand differ (C2) is in the GDD ([M_Magic_Orb](GDD/02_Systems/Combat/M_Magic_Orb.md)). Reactions (C4) and Quality strengthening an effect (C5) have to be thought through again with modifiers.
> - **Gathering:** one timber for each realm (G4) is in the GDD, without traits: Ironwood, Ash Wood, Ebony, Willow. Which realm grows which is open with the sources of all raws. The "Elements" a realm gives no longer exist as material properties; the door tiers are those of the tree ([Progression › Doors](GDD/06_Balancing/Progression.md#doors)).
> - **Factory:** a weapon is always joined by hand (against F2), and a Bound Tool works a station where this paper has rune engines.
> - **Full Walkthrough:** the three workshop tiers are cut (W3 and steps 2–4).

**Contents:** [The Game in Short](#the-game-in-short) · [Combat](#combat) · [Gathering](#gathering) · [Crafting](#crafting) · [Factory](#factory) · [Full Walkthrough](#full-walkthrough)

---

## The Game in Short

One to four artisans run a weapon workshop floating in the void. Letters order weapons. Magic Doors lead to realms where a horde closes in while the team gathers. What they bring home becomes weapons: some are delivered for gold, some go into their own four slots and attack by themselves on the next expedition.

What is roguelike:

- **Every expedition is a run.** The realm is rolled fresh, the horde grows until the team leaves, and whoever bleeds out loses their cargo.
- **Nothing is gained inside a run.** Power comes only from the weapons forged at home.
- **The workshop is what persists:** gold, reputation, tiers, doors, factories.

---

## Combat

### How it plays

- No attack button. Up to four weapons attack by themselves; the player moves, rolls and harvests.
- A weapon is two parts, and each part has one job:

  | Part | Decides | Examples |
  | --- | --- | --- |
  | Foundation | **How** the attack is delivered | Hilt: arc around the player. Short Shaft: fast single orb. Long Shaft: slow orb |
  | Payload | **What** it does on a hit | Base Damage and the Element's effect: Impact, Burn, Chill, Chain, Burst |

- Minor Fauna hurt by touch; beasts and guardians telegraph, and the roll answers them.
- Downed players are revived by hand; bleeding out sends them home without their cargo.

### Proposal

A build is written at the bench, in the manner of Noita's wands, but with two parts instead of a spell list.

1. **Staff and wand differ.** A Long Shaft's orb is slow and passes through every enemy in its line; a Short Shaft's orb is fast and stops at the first.
2. **The foundation's material adds a trait** (a behaviour, not a number):

   | Material | Trait |
   | --- | --- |
   | Bog Oak | None |
   | Ironwood | Larger attack: wider arc, bigger orb |
   | Thorned Pelt | Enemies that touch the wielder are hurt |

3. **Effects react across weapons.** This is where four slots become a build:

   | On the target | Hit by | Result |
   | --- | --- | --- |
   | Chill | Impact | Shatter: the target breaks and hurts those beside it |
   | Burn | Burst | The blast spreads Burn to everything it hits |
   | Any effect | Chain | The jump carries that effect to the next targets |

4. **Quality matters for your own weapons.** The Quality tier sets how strong the Element's effect is: Crude has none, Standard the normal one, Masterwork and Flawless stronger. Hand work is then worth doing for the team's own slots, not only for letters.
5. **A full wipe costs the weapons.** When the whole team bleeds out, the weapons in their slots stay in the realm with the cargo. The starter sword is always given back.

### Decisions

| ID | Question | Answer |
| --- | --- | --- |
| C1 | Foundation decides the delivery, payload decides the effect | **Yes** |
| C2 | Staff orb pierces, wand orb is fast and single-target | **Yes** |
| C3 | Foundation materials give traits | **Yes** |
| C4 | Reactions between effects of different weapons | **Yes** |
| C5 | Quality tier strengthens the Element's effect; changes locked constraint 2 | **Yes** |
| C6 | A full team wipe loses the weapons in the slots; the starter sword comes back | **Yes** |
| C7 | No levelling and no temporary pickups inside a run | **Yes** |

---

## Gathering

### How it plays

- A door opens onto one realm. Ore veins and timber are harvested by holding interact; the harvester stands still while their weapons keep attacking.
- Essences drop from mobs: by chance from the horde, always from beasts.
- Each realm has four bands: Entry, Outer Grounds, Deep Grounds, Apex Arena. Rarer materials lie deeper.
- Realm Pressure rises every minute and makes each wave larger. Backpack space and letter deadlines do the rest.
- The Aether Chute in the Entry sends cargo home mid-run.

What each realm gives:

| Realm | Door | Blade ore | Core essence | Foundation | Elements |
| --- | --- | --- | --- | --- | --- |
| L01 Verdant Corruption | Owned at start | Iron | Verdant Essence | Bog Oak, Ironwood, Thorned Pelt | Physical, Arcane |
| L02 Pyroclastic Trench | Tier 2 | Obsidian, Brimstone, Iron | Salamander Ichor | None | Fire |
| L03 Astral Quarry | Tier 3 | Quartz, Star Metal | Void Slime Core | None | Arcane, Lightning |
| L04 Frostbite Cavern | Tier 3 | Glacial Ice-Ore, Iron | Wraith Essence | None | Frost |

### Proposal

1. **A run lasts 5–8 minutes**, not 2–4, so the horde has time to grow.
2. **Only beasts and guardians interrupt harvesting.** A touch from the horde hurts but does not stop the strike.
3. **L02 and L04 get a horde mob each**, so every realm has waves. Each drops a second essence of its realm.
4. **Every realm grows one timber of its own**, from the names already in the docs (Ash Wood, Ebony, Willow), each with a foundation trait. Today every foundation comes from L01.
5. **Every door opening rolls one omen** from the first hour on, not only in Prestige: e.g. Swarming, Frenzied, Bountiful.
6. **Rare nodes are guarded.** Striking a glowing node calls a beast.

### Decisions

| ID | Question | Answer |
| --- | --- | --- |
| G1 | Target run length 5–8 minutes | **Yes** |
| G2 | Horde touches do not interrupt harvesting; beasts and guardians do | **Yes** |
| G3 | One new horde mob each for L02 and L04, dropping a second essence | **Yes** |
| G4 | One timber per realm, with its own foundation trait | **Yes** |
| G5 | An omen on every door opening from the start of the campaign | **Yes** |
| G6 | Rare nodes call a beast when struck | **Yes** |
| G7 | Nodes are the only source of ore and timber | **Yes** |

---

## Crafting

### How it plays

- Three pipelines, all worked by hand:

  | Part | Stations | Quality is set at |
  | --- | --- | --- |
  | Blade | Smelting Forge → Anvil → Quenching Basin (from Tier 3) | Anvil strikes |
  | Hilt or shaft | Lathe (from Tier 2) → Carving Bench | Carving cuts |
  | Core | Arcane Extractor → Purity Distiller (both from Tier 2) | Holding the heat |

- Two parts are joined at the Assembly Bench: hilt and blade make a sword, shaft and core a wand or staff.
- Skipping the timing still gives a Standard part; good timing gives Masterwork or Flawless. Nothing is ever destroyed.
- A second player at a station speeds it up.

### Proposal

Crafting grows in four ways: better materials, higher Quality demanded, larger orders, and more stations and steps to master.

| Stage | Stations | Team makes | Who orders | Slots |
| --- | --- | --- | --- | --- |
| Tier 1 | Smelting Forge, Anvil, basic Carving Bench, Assembly Bench | Swords only | Adventurers Guild, City Garrison: single Standard swords | 2 swords |
| Tier 2 | + Lathe, Arcane Extractor, Purity Distiller | + wands and staves | Arcane Academy, SOS Dispatch: Masterwork, rush orders, first batches | + 1 wand |
| Tier 3 | + Quenching Basins, and one new step per pipeline | + the finished form of every part | Eccentric Collectors: Flawless pieces with exact materials | + 1 wand |
| Finale | The Great Crucible | The Uber-Weapon | The team itself | + the Uber-Weapon |

1. **Tier 1 is swords only.** Blades come from the forge and anvil, hilts are cut at the basic Carving Bench.
2. **Each pipeline gets one new step at Tier 3.** For blades it is quenching. The steps for foundations and cores are still to be designed.
3. **Weapon slots open with the tiers:** two sword slots, then one wand slot per tier.
4. **One hand-made weapon takes about two minutes solo**, about one with two players. Stations never get faster; the factory is the answer to volume.
5. **A weapon stays two parts.**

### Decisions

| ID | Question | Answer |
| --- | --- | --- |
| K1 | Only material, demanded Quality and order size scale | **No: crafting also gains stations and steps** |
| K2 | All stations available from Tier 1 | **No: stations unlock by tier, as the docs say** |
| K6 | A basic Carving Bench stands from Tier 1, so Tier 1 makes swords | **Yes** |
| K7 | Unlocking the listed stations is enough | **No: each pipeline also gets a new step at Tier 3** |
| K3 | Weapon slots unlock with workshop tiers (2 → 3 → 4) | **Yes** |
| K4 | Station speed never upgrades | **Yes** |
| K5 | Exactly two parts per weapon | **Yes** |

---

## Factory

### How it plays

- At Tier 2 the East Wing opens and the team buys a void room: a factory floor behind a see-through door.
- Players place stations and give each imp a route. Rune engines work the stations; imps carry.
- Factory parts are always Standard. Only a player at a station makes Masterwork or Flawless.
- Factories never gather. Raw materials go in through the supply hatch from expeditions.
- The room keeps working while the team is in a realm.

### Why it is needed

- **Hordes bring volume.** A longer run under a bigger horde returns more material than four hands can process.
- **Orders grow into batches** that hand work cannot fill before the deadline.
- **It frees hands for what pays best:** Flawless commissions and the team's own weapons, which are stronger the better they are made.
- **It gives stay-at-home players a second game** while others are in a realm.

### Proposal

1. **The factory can assemble.** A line can run from raw material to finished Standard weapon with nobody present, so plain batch orders fill themselves.
2. **Factory weapons can be equipped.** They are the cheap way to fill a slot or re-arm after a wipe.
3. **Imps come from finished batch contracts**, and one can be bought from the Void Merchant.
4. **No upkeep.** Imps need no food or pay; the cost of a factory is the material it eats.
5. **Rooms are bought one by one**, the first at Tier 2, up to the eight door slots of the tower.

### Decisions

| ID | Question | Answer |
| --- | --- | --- |
| F1 | The factory is part of the design now, without the prototype's playtest gate | **Yes** |
| F2 | Final assembly always by a player | **No: a factory can assemble too** |
| F3 | Players may equip factory-made weapons | **Yes** |
| F4 | No upkeep for imps | **Yes** |
| F5 | At most two void rooms | **No: more rooms can be bought, up to the tower's eight door slots** |

---

## Full Walkthrough

### How it plays

1. **First ten minutes.** The team stands in the workshop with a starter sword each. A Guild letter asks for an iron sword. They open the Verdant Corruption, chop Bog Oak and mine Iron while the first waves arrive, and leave when the backpacks are full. They smelt, hammer, carve, join, and send the sword through the Mailbox Nexus.
2. **Tier 1, Rustic Forge.** Swords only, two slots each. More letters than hands. The team learns the timing at the anvil, forges better swords for itself, and stockpiles the essence that Bramble Stalkers drop for later.
3. **Tier 2, Arcane Atelier.** Within the first hour. The Lathe and the Extractor arrive, and with them wands, staves and a third slot. The Pyroclastic Trench brings Fire. The Academy pays for Masterwork staves, SOS letters demand speed. The first void room takes over the plain swords, from ore to finished weapon.
4. **Tier 3, Astral Armotheca.** The Astral Quarry and the Frostbite Cavern bring Lightning and Frost. Every pipeline gains its last step and the fourth slot opens. Collectors want Flawless work. More void rooms carry the volume. The Apex gates open in every realm.
5. **Four guardians.** Each drops one Primordial Catalyst, carried home through the horde and set on its pedestal.
6. **The ritual.** In the Crucible Hall the whole team forges the Uber-Weapon in four phases. The campaign is won.
7. **Prestige.** One player carries the Uber-Weapon as a fifth weapon. Guardians return, mobs are stronger, omens are harsher, letters pay more, the Celestial Court starts ordering. The Uber-Weapon can be forged again for the next rank.

### Proposal

1. **The campaign persists; only expeditions are runs.** The workshop can never be lost.
2. **A first clear takes about 6–8 hours.** The first tier-up comes within the first hour.
3. **The Uber-Weapon is wielded.** After the ritual one player carries it into Prestige as a fifth weapon, the reward for winning.
4. **Solo is the same game.** Waves spawn per player, so the horde is already smaller; revive is replaced by one self-revive per run.

### Decisions

| ID | Question | Answer |
| --- | --- | --- |
| W1 | No campaign permadeath; the workshop always persists | **Yes** |
| W2 | About 6–8 hours to the first Uber-Weapon | **Yes** |
| W3 | First tier-up within the first hour | **Yes** |
| W4 | The Uber-Weapon is wielded in Prestige as a fifth weapon | **Yes** |
| W5 | Solo players get one self-revive per run | **Yes** |
| W6 | Prestige is the only endless mode | **Yes** |

---

## Still to Design

What the answers leave open:

- Two horde mobs, for L02 and L04, and the essences they drop.
- Three timbers (Ash Wood, Ebony, Willow): which realm grows which, and each one's foundation trait.
- The Tier 3 step of the foundation pipeline and of the core pipeline.
- The list of omens for the campaign, and the harder ones for Prestige.
- How strong an Element's effect is per Quality tier, and the values of the three reactions.
- How the Uber-Weapon attacks.
- The factory's rules, taken from the [Void Factory prototype](Development_Phases/Prototype_Void_Factory.md), with assembly by rune engine and more than one room.
