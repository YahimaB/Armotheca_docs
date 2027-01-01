---
id: M_Workshop_Save
type: mechanic
system: Progression
status: Draft
---

# The Saved Workshop

> **System:** [_Progression_System](_Progression_System.md) · **Technical:** [_Core_Module › Saving](../../../Technical_Design/Core/_Core_Module.md#saving)

## Summary

A workshop goes on where the team left it. It is saved on the machine of the host, by itself, and a player can have several.

**Contents:** [Several Workshops](#several-workshops) · [What Is Kept](#what-is-kept) · [When It Is Saved](#when-it-is-saved) · [Players](#players) · [A Save That Cannot Be Read](#a-save-that-cannot-be-read)

## Several Workshops

- **There is a fixed number of places for workshops.** Whoever hosts chooses one: a workshop to go on with, or a free place, where a new one begins ([UI_Saved_Workshops](../../05_UI/Screens/UI_Saved_Workshops.md)).
- **A workshop can be given up.** The game asks once more before it deletes one, because nothing brings it back.
- **It belongs to the host.** Guests join the workshop of the host and save nothing of it on their machines.

## What Is Kept

Everything the team has reached, and the workshop as it stood:

- **The team:** gold and reputation, the researches with the points paid so far and the weapons on the racks, the size of the backpacks.
- **The floor:** every station and storage in its place, with all that lies in it, the work it is set to, a job that has begun and its fire; the helpers that sit there, and their lines.
- **What lies loose,** where it lies.
- **The letters** with what has been sent for them, and the goods of the merchant.
- **What each player has** ([Players](#players)).

Time stands still while the workshop is closed. A letter has as long left as when the team went, and what was Hot is as Hot as before.

Where the players stood is not kept: everybody begins at the entrance.

## When It Is Saved

- **By itself:** every now and then, soon after something important has happened (a letter was paid, a research was done, something was bought or built), and when the host leaves.
- **Nobody has to think of it,** and there is no button for it. A game that breaks off loses a moment of work at most.

## Players

- **The workshop remembers every player** who was there, with the backpack and the weapon slots. A guest who comes back to it has their things again, minutes or weeks later.
- **Meanwhile nobody can reach them.** What the others need should be put down before a player leaves.
- **A player is known by their machine,** not by their name. Of two players on one machine only the first one is remembered.

## A Save That Cannot Be Read

- **The state before the last one is kept too.** If the last one is damaged, the workshop goes on from there, and the host is told.
- **When only a part of a workshop cannot be read,** the rest of it is there and can be played. The host is told at once, and this time nothing is saved: so the workshop stays as it was, for a later version of the game that may read it.
- **When neither can be read, or a newer version of the game has made it,** the place says so. Such a workshop cannot be opened, and nothing is written over it. The player may delete it.

## Tunable Parameters

Values: [Progression › Saving](../../06_Balancing/Progression.md#saving)

| Parameter | Meaning |
| --- | --- |
| Places | How many workshops a player can have |
| Time between two saves | How much work is lost at most |

## UI

- [UI_Saved_Workshops](../../05_UI/Screens/UI_Saved_Workshops.md): choosing, beginning and deleting a workshop.

## Dependencies

- [F07_Co_Op › The Session](../../01_Features/F07_Co_Op.md#the-session): who hosts, and who joins.

## Used By

- [F05_Shop_Progression](../../01_Features/F05_Shop_Progression.md), [F07_Co_Op](../../01_Features/F07_Co_Op.md)
