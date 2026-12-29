---
id: Viral_Ideas
type: overview
status: Draft
---

# Viral Ideas

> **Vision:** [Vision](Vision.md) · **Features:** [_Feature_List](../01_Features/_Feature_List.md)

Possible features meant to make *Armotheca* spread through clips, screenshots and streams. None of them is part of the design yet. An idea that is adopted becomes a mechanic in its owner doc and leaves this file; an idea that is dropped is struck through here with the reason.

## What Spreads

The co-op hits this list learns from (*R.E.P.O.*, *PEAK*) and the single-player *Drunken Goddess Reflux* share three traits:

1. **A clip reads in a few seconds without sound or UI.** Viewers must see what went wrong, not read it from a number.
2. **Failure is funnier than success**, and a friend usually causes it. The current design makes failure a number (a Crude tier, a missed deadline); these ideas give it a picture or a story.
3. **Streamers get something to react to**: a character, their chat, their friend's voice.

Every idea below keeps the [Locked Constraints](Vision.md#locked-constraints) unless its Conflicts line says otherwise.

## Ideas

| # | Idea | Builds on | Cost |
| --- | --- | --- | --- |
| 1 | [Downed Friends Are Cargo](#1-downed-friends-are-cargo) | Carry model, downed, Aether Chute | Low |
| 2 | [Reply Letters](#2-reply-letters) | Letter flow, weapon naming, client archetypes | Low |
| 3 | [Crude Weapons Look Crude](#3-crude-weapons-look-crude) | Quality tiers | Medium (art) |
| 4 | [Two Players, One Anvil](#4-two-players-one-anvil) | Anvil, processing mini-game | Medium |
| 5 | [Chat Commissions](#5-chat-commissions) | Letter flow, Mailbox Nexus | Medium (platform) |

### 1. Downed Friends Are Cargo

**Pitch:** a teammate can pick a downed player up into their hands like any other world object, carry them, and throw them into the [E_Aether_Chute](../03_Entities/Props/Interactive/E_Aether_Chute/E_Aether_Chute.md). The downed player drops out of the workshop's receiving basket, and the workshop crew has to deal with them.

- **The clip:** a limp artisan carried past a horde, stuffed into a chute, landing in a basket of ore at home.
- **Why it matters for play:** today a bleed-out drops the backpack in the realm ([M_Health_And_Downed](../02_Systems/Combat/M_Health_And_Downed.md)). A chuted player could arrive with their backpack, so sending a friend home is a real choice between reviving them on the spot and saving their cargo.
- **Builds on:** [M_Inventory_Player](../02_Systems/Inventory/M_Inventory_Player.md) (hands hold one world object), [M_Health_And_Downed](../02_Systems/Combat/M_Health_And_Downed.md), the chute's delay and basket.
- **Conflicts:** none. The chute accepts only items today, so its doc gains a new rule.
- **Open questions:**
  - Is the chuted player still downed in the workshop, or revived on landing?
  - Can a downed player be thrown at other things: into a door, at a mob, onto a station?
  - Does carrying a player slow the carrier more than carrying a resource?

### 2. Reply Letters

**Pitch:** after a dispatch, the client sometimes writes back about what happened with the weapon, built from its name ([M_Weapon_Naming](../02_Systems/Crafting/M_Weapon_Naming.md)), Quality tier, element and the client archetype. A Crude weapon gets a disaster, a Flawless one a legend. Example: *"The Crude Frost Willow Wand froze our captain to his throne. Payment enclosed. Do not write again. — City Garrison."*

- **The clip:** a screenshot of a letter. Text is the cheapest thing to share and needs no video.
- **Why it matters for play:** gives a failed or sloppy delivery a reward of its own (a laugh) and gives the clients from the [_Client_Roster](../03_Entities/NPCs/Clients/_Client_Roster.md) a voice without ever showing them, which keeps the rule that clients appear only as letters.
- **Builds on:** [M_Letter_Flow](../02_Systems/Orders/M_Letter_Flow.md) (the Mailbox Nexus already delivers letters), weapon naming, client archetypes.
- **Conflicts:** none. Replies carry no gold, reputation or criteria, so they change no balance.
- **Open questions:**
  - Templates with slots per archetype, or hand-written lines per element and tier?
  - Do replies pile up somewhere the team can reread them, such as a wall of pinned letters in the workshop?
  - Can a reply refer back to an earlier delivery ("The second sword you sent was also on fire")?

### 3. Crude Weapons Look Crude

**Pitch:** the Quality tier changes how a weapon looks, never what it does. Crude blades come out bent and lumpy, Crude wands fizzle and smoke, Standard looks plain, Masterwork clean, and Flawless glows ([M_Quality](../02_Systems/Crafting/M_Quality.md) already gives Flawless a particle glow).

- **The clip:** a player fighting a boss with a banana-shaped sword.
- **Why it matters for play:** players read a weapon's tier at a glance in the world, without opening any UI, and a botched mini-game becomes a visible joke instead of a number.
- **Builds on:** Quality tiers; the weapon models need a variant or a deformation per tier.
- **Conflicts:** none, as long as it stays visual. Behaviour quirks (a wand that fires backwards) would break locked constraint 2 and are out.
- **Open questions:**
  - One deformation applied to every model (bend, noise, scorch) or hand-made variants?
  - Does every weapon family get every tier look, or only swords and wands?

### 4. Two Players, One Anvil

**Pitch:** the anvil gets an optional second player. One holds the hot blank with tongs, the other strikes in rhythm. A Perfect strike is cleaner than solo work; an Off-beat strike sends sparks into the holder, who flinches and drops the blank on the floor.

- **The clip:** one friend with terrible rhythm and another friend's face full of sparks.
- **Why it matters for play:** makes pillar 1, hands-on teamwork, physical at the most iconic station.
- **Builds on:** [E_Anvil](../03_Entities/Props/Workstations/E_Anvil/E_Anvil.md), the strike timing of [M_Processing_Mini_Game](../02_Systems/Processing/M_Processing_Mini_Game.md), cooperative stations in [M_Continuous_Interaction](../02_Systems/Interaction/M_Continuous_Interaction.md).
- **Conflicts:**
  - The anvil is an exclusive station today ([M_Continuous_Interaction](../02_Systems/Interaction/M_Continuous_Interaction.md)); it would become cooperative for up to two.
  - A dropped blank must not lose Quality or material, so the mini-game rule that failure never destroys materials still holds.
  - Solo play must stay equal: a lone smith works the anvil exactly as now (locked constraint 4).
- **Open questions:**
  - Does the pair reach a better Quality than a solo smith, or is it only faster and funnier?
  - Does the same pattern fit another station (two hands on the lathe, one feeding the forge's bellows)?

### 5. Chat Commissions

**Pitch:** a streamer can let their viewers send letters. A viewer picks a weapon type, an element and a few words; the letter arrives through the Mailbox Nexus with the viewer's name, and the delivered weapon carries it in its name.

- **The clip:** the streamer reading a ridiculous viewer letter aloud, then failing it.
- **Why it matters for play:** streamers spread games their chat can touch. A viewer whose name ends up on a weapon shares the clip.
- **Builds on:** [M_Letter_Flow](../02_Systems/Orders/M_Letter_Flow.md), [M_Commission_Criteria](../02_Systems/Orders/M_Commission_Criteria.md) (viewers choose only criteria that already exist), [E_Mailbox_Nexus](../03_Entities/Props/Interactive/E_Mailbox_Nexus/E_Mailbox_Nexus.md).
- **Conflicts:** none in the design. It needs a streaming-platform integration and a moderation filter for viewer text, both technical work.
- **Open questions:**
  - Do chat letters replace some regular letters or come on top of them, and what do they pay?
  - Free-text lines from viewers, or only picks from lists so no moderation is needed?
  - Which platforms first?
