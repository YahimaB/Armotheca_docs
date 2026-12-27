---
id: M_Material_Transport
type: mechanic
system: Processing
status: Draft
---

# Material Transport (Carrying Between Stations)

> **System:** [_Processing_System](_Processing_System.md) · **Technical:** [_Processing_Module](../../../Technical_Design/Processing/_Processing_Module.md)

## Summary

How a material gets from one station to the next. Each of the eight states moves in its own way, so every tier that brings a new state brings a new problem of moving it.

## Rules

### Units and Movers

1. **Every material is counted in units**, whatever its state. A recipe takes and gives whole units ([M_Resource_Processing](M_Resource_Processing.md#chains)).
2. **Three things move a unit:**

   | Mover | Moves | Limit |
   | --- | --- | --- |
   | A player's hands | One solid, or one vessel with one unit in it ([M_Carry_Model](../Interaction/M_Carry_Model.md)) | The player is busy |
   | An imp | What a pair of hands can: one solid, or one unit in the vessel it was given | One route, in its own room |
   | A link | One state, from one place to its neighbour, without anyone | It is built, and it stays where it is |

3. **Only a solid is carried bare.** Every other state needs its vessel, its link, or a holder.
4. **Only solids go into a backpack.** A filled vessel stays in the hands.

### The Eight States

5. Each state has one word for how it is moved.

   | State | Tier | It is moved by | By hand or imp | Link | Store | What goes wrong | How it is put right |
   | --- | --- | --- | --- | --- | --- | --- | --- |
   | Solid | I | **Carrying** | Bare | — | Rack | Nothing | — |
   | Flame | I | **Feeding** | An ember in an Ember Pot | — | The station's own hearth | The fire goes out without Charcoal | Relit with an ember from a burning fire |
   | Paste | II | **Hurrying** | Pot | — | Lidded Pot | Sets hard if left | The lump is softened again at the station that made it |
   | Molten | III | **Pouring** | Ladle, a few steps at most | Channel | None: it must be used | Sets when it cools | The lump is melted again |
   | Powder | III | **Containing** | Sack | Hopper | Bin | Spills when the carrier sprints, jumps or rolls | The pile is swept back into a Sack |
   | Liquid | IV | **Piping** | Phial | Pipe | Tank | Two liquids in one pipe mix and arrive Tainted | Made Pure again at the Moon Stand |
   | Essence | V | **Shielding** | Inside a holder, carried like a solid | — | Rack, apart from anything Pure | Leaks from its holder; spoils what is Pure beside it | Charged again; the Pure thing made Pure again |
   | Vapour | VI | **Catching** | A bound wisp in its Jar | — | Jar | Drifts off into the void; a bound wisp fades | Nothing: smoke is free |

6. **Solid: carrying.** One in the hands, one per imp. Solids wait on Racks, one kind per Rack.
7. **Flame: feeding.** A fire is not carried down a line. Every station that works with fire burns Charcoal, which arrives like any solid. A fire that runs out goes dark and its station stops. It is lit again with an ember taken from any burning fire in an Ember Pot; the ember dies if the way is too long.
8. **Paste: hurrying.** A paste is taken from its Mixer in a Pot and has to reach the next station before it sets. A Lidded Pot keeps it soft for as long as the lid is on. Paste has no link: the answer is a short way.
9. **Molten: pouring.** A Ladle carries one unit only a few steps before it sets. A Channel runs molten metal from a Mixer into the station beside it. Nothing stores it, so the station that takes it stands next to the one that makes it.
10. **Powder: containing.** A Sack carries one unit, and a carrier who sprints, jumps or rolls spills it as a pile on the floor. An imp only walks, so it never spills. A Hopper feeds the station beside it from a Bin.
11. **Liquid: piping.** A Phial carries one unit. A Pipe runs any distance from a Tank or a station to a station, and it holds one liquid: a second liquid let into a Pipe that is not empty mixes with the first.
12. **Essence: shielding.** An essence is never loose. It sits in a holder (a charge in a Shard, a spirit in a Bound Tool, a mob's essence in its husk or in a Core), and the holder is carried like a solid. Charge leaks out with time ([M_Material_States](M_Material_States.md)). A Rack of holders that stands beside something Pure spoils it.
13. **Vapour: catching.** Smoke rises from a fire station while it works and is gone, because the rooms have no ceiling. A Wisp Snare that stands beside that station catches it and gives a Smoke Wisp in a Jar. The Jar is carried like a solid, and the wisp in it fades.

### What Travels With a Material

14. **Conditions keep fading on the way.** Hot, Cold and Charged are lost with time in the hands, on an imp, in a store and on a station alike. A material that lost its condition is the plain material again and goes back to its Stand.
15. **Tier VII takes two limits away.** A Sealed material keeps its conditions, so it can travel as far as the team likes. The Frost Stand freezes a liquid into a block that is carried like a solid, without a Phial, until it thaws.
16. **Two things must not be neighbours:**
    - A Tainted material or an essence holder beside a Pure one: the Pure one stops being Pure.
    - A Volatile powder beside a fire: it bursts.
17. **A spilled or dropped Volatile powder bursts.** The burst throws back players and loose items around it. It hurts nobody, and the unit is gone.
18. **A mishap costs time, not rare things.** A set paste or metal is worked again, a pile is swept up, a mixed liquid is made Pure. Only what the workshop can always make again is truly lost: smoke, a faded wisp, a burst unit of powder, a thawed block left on the floor.

### Imps, Links and Stores

19. **An imp has one route:** take from one place, bring to another. Without a vessel it carries solids; given a vessel, it carries that vessel's state instead. It stays in its void room and never gathers or fights. A Bound Tool works a station; an imp carries between stations.
20. **A link joins two places that stand side by side on the building grid** and moves one state one way:

    | Link | State | Reach | Rule |
    | --- | --- | --- | --- |
    | Channel | Molten | The next station only | The metal sets in a longer one |
    | Hopper | Powder | From a Bin into the station beside it | Nothing spills |
    | Pipe | Liquid | Any distance | One liquid at a time |

21. **A store holds one material.** A store keeps a material from setting or spilling, but not from fading: only Sealed does that.
22. **Vessels, links and stores come with their state.** They need no research of their own: the first station of a tier that makes a new state brings what moves it. They are built from the building menu like stations ([M_Station_Building](M_Station_Building.md)).

## Player Input

A vessel is picked up, carried and put down like any item. Filling it at a station or a store and emptying it into one are instant interactions ([M_Instant_Interaction](../Interaction/M_Instant_Interaction.md)); sweeping a pile into a Sack is a short hold ([M_Continuous_Interaction](../Interaction/M_Continuous_Interaction.md)). Links and stores are placed on the grid like stations.

## Tunable Parameters

Values are not set yet. Walking speed and patience of an imp, and the size of the grid, are first guesses in the [Void Factory prototype](../../../Development_Phases/Prototype_Void_Factory.md#values).

| Parameter | Meaning |
| --- | --- |
| Set time | How long a paste stays soft in a Pot and a metal molten in a Ladle |
| Ember life | How long an ember lasts in an Ember Pot |
| Fuel | How much work a fire does on one unit of Charcoal |
| Wisp life | How long a wisp lasts in its Jar |
| Thaw time | How long a frozen block stays solid |
| Store size | How many units a Rack, Lidded Pot, Bin and Tank hold |
| Pipe flow | How fast a unit travels through a Pipe |
| Burst | How far a bursting powder throws things |

## Edge Cases

- A player who is downed or leaves the session drops a filled vessel where they stand: powder falls as a pile, a liquid is spilled, a paste or a molten metal sets where it lies.
- A vessel holds one material. A vessel that last held something Tainted does not taint the next thing put into it.
- An imp whose target is full waits there with its unit; what it holds keeps setting and fading.
- A link cannot be lifted while something is in it.

## Feedback

What a vessel holds is seen from outside: the colour and the level in a Phial, the glow in a Ladle, the bulge of a Sack. A material that is about to set, fade or thaw shows it before it happens: a paste skins over, a ladle dims, a wisp thins.

## UI

- [UI_Building_Menu](../../05_UI/Screens/UI_Building_Menu.md): links and stores beside the stations.
- [UI_Interaction_Prompt](../../05_UI/Hud/UI_Interaction_Prompt.md): fill, pour and sweep.

## Dependencies

- [M_Material_States](M_Material_States.md): the states and the conditions that fade.
- [M_Resource_Processing](M_Resource_Processing.md): the stations a material travels between.
- [M_Carry_Model](../Interaction/M_Carry_Model.md): what a player's hands and backpack hold.
- [M_Station_Building](M_Station_Building.md): placing links and stores on the grid.

## Used By

- [F02_Weapon_Crafting](../../01_Features/F02_Weapon_Crafting.md)

## Open Questions

- **Where imps come from in the technology tree.** Today one comes with every finished batch contract and the [Void Merchant](../Progression/M_Void_Merchant.md) sometimes sells one. Should binding an imp be a research of Tier II, beside the Bound Tool?
- Imps stay in a void room. Is the Workshop Hall hand work only, or do links work there too?
- How a material crosses from the workshop into a void room and back when it is not a solid: only solids fit the supply hatch.
- Which stations have a fire that burns Charcoal: every station of fire, or every Stand as well?
- Essence has no link. A conduit that carries charge was left out because no recipe moves loose charge; it is the first thing to add if one does.
- Can a player or an imp step over a Channel and a Pipe, or do they block the way like a station?
- Rules 16 to 18 and all four edge cases are working assumptions.
