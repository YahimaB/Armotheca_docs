---
id: M_Material_Transport
type: mechanic
system: Processing
status: Draft
---

# Material Transport (Carrying Between Stations)

> **System:** [_Processing_System](_Processing_System.md) · **Technical:** [_Automation_Module](../../../Technical_Design/Automation/_Automation_Module.md)

## Summary

How a material gets from one station to the next. Each of the eight states moves in its own way, so every tier that brings a new state brings a new problem of moving it.

## Rules

### Units and Movers

1. **Every material is counted in units**, whatever its state. A recipe takes and gives whole units ([M_Resource_Processing](M_Resource_Processing.md#chains)).
2. **Three things move a unit:**

   | Mover | Moves | Limit |
   | --- | --- | --- |
   | A player's hands | One solid, or one vessel with one unit in it ([M_Carry_Model](../Interaction/M_Carry_Model.md)) | The player is busy |
   | An imp | What a pair of hands can: one solid, or one unit in a vessel | One route and one state, in its own room |
   | A link | One state, from one place to another, without anyone | It has to be laid, and most links reach only the neighbour |

3. **Only a solid is carried bare.** Every other state needs its vessel, its link, or a holder.
4. **Only solids go into a backpack.** A filled vessel stays in the hands. Every raw is a solid: essences come home in their husk, ichor and sap as clots.
5. **Vessels are always at hand.** A player with free hands who takes a paste takes it in a Pot, and emptying the Pot frees the hands again. Nobody looks for empty vessels, builds them or puts them away. A vessel is therefore a limit on how something is carried, never a thing to manage.

### The Eight States

6. Each state has one word for how it is moved.

   | State | Tier | It is moved by | By hand or imp | Link | Store | What goes wrong | How it is put right |
   | --- | --- | --- | --- | --- | --- | --- | --- |
   | Solid | I | **Carrying** | Bare | — | Rack; a Raw Shelf for raws | Nothing | — |
   | Flame | I | **Feeding** | An ember in an Ember Pot | — | The station's own hearth | The fire goes out without Charcoal | Relit with an ember from the Emberheart Forge or any burning fire |
   | Paste | II | **Hurrying** | Pot | — | Lidded Pot | Sets hard if left | The lump is softened again at the station that made it |
   | Molten | III | **Pouring** | Ladle, a few steps at most | Channel | None: it must be used | Sets when it cools | The lump is melted again |
   | Powder | III | **Containing** | Sack | Hopper | Bin | Spills when the carrier sprints, jumps or rolls | The pile is swept back into a Sack |
   | Liquid | IV | **Piping** | Phial | Pipe | Tank | Two liquids in one pipe mix and arrive Tainted | Made Pure again at the Sky Stand |
   | Essence | V | **Shielding** | Inside a holder, carried like a solid | — | Rack, apart from anything Pure | Leaks from its holder; spoils what is Pure beside it | Charged again; the Pure thing made Pure again |
   | Vapour | VI | **Catching** | A bound wisp in its Jar | — | Jar | Drifts off into the void; a bound wisp fades | Nothing: smoke is free |

7. **Solid: carrying.** One in the hands, one per imp. Solids wait on Racks, one kind per Rack; raws on a Raw Shelf, which holds far more.
8. **Flame: feeding.** A fire is not carried down a line; it is fed where it burns ([Fires](#fires)).
9. **Paste: hurrying.** A paste is taken from its Mixer in a Pot and has to reach the next station before it sets. A Lidded Pot stops its clock for as long as the paste stays in it. Paste has no link: the answer is a short way.
10. **Molten: pouring.** A Ladle carries one unit only a few steps before it sets. A Channel runs molten metal from a Mixer into the station beside it. Nothing stores it, so the station that takes it stands next to the one that makes it.
11. **Powder: containing.** A Sack carries one unit, and a carrier who sprints, jumps or rolls spills it as a pile on the floor. An imp only walks, so it never spills. A Hopper feeds the station beside it from a Bin.
12. **Liquid: piping.** A Phial carries one unit. A Pipe runs any distance from a Tank or a station to a station or a Tank. It keeps a film of the last liquid it carried: the first unit of another liquid arrives Tainted, and from then on the Pipe carries the new one.
13. **Essence: shielding.** An essence is never loose. It sits in a holder, and the holder is carried like a solid. Holders are the four mob essences in their husk and the Charged Shard, whose charge leaks out with time ([M_Material_States](M_Material_States.md)). A Rack of holders that stands beside something Pure spoils it.
14. **Vapour: catching.** Smoke rises from the Cinder Kiln and the Emberheart Forge with every piece they finish and is gone, because the rooms have no ceiling. A Wisp Snare that stands beside the station catches it and gives a Smoke Wisp in a Jar. The Jar is carried like a solid, and the wisp in it fades.

### Fires

15. **Eight stations have a fire.** Two feed it with what they work on anyway: the Cinder Kiln burns the wood it chars, and the Emberheart Forge takes Charcoal in its recipe. These two never go out. Six burn Charcoal on the side and stop without it:

    | Station | Tier |
    | --- | --- |
    | Ember Stand | I |
    | Whirling Cauldron | II |
    | Mingling Crucible | III |
    | Essence Alembic | IV |
    | Sand Hearth | VI |
    | Twining Forge | VIII |

    The Mingling Crucible also takes Charcoal into its steel; that piece is an ingredient and feeds no fire. From a player's hands Charcoal goes into the melt first and into the fire when the melt has its piece; an imp feeds the fire first, so one line of Charcoal keeps both going. No other station burns anything: the rest of the Stands, the Circles and the cold Mixers work by magic alone.
16. **A hearth is fed like any station.** A player or an imp brings Charcoal; one piece lasts for several jobs, and a hearth holds two. A new station comes with a lit hearth and its first piece.
17. **A hearth that runs empty glows on for a while.** Charcoal that arrives in time catches by itself. After that the hearth is dark, and the station stands still until somebody brings an ember in an Ember Pot. The ember dies if the way is too long.
18. **The living coal of the Emberheart Forge never goes out,** so there is always one place to take an ember from. Any other burning fire gives one as well.

### What Travels With a Material

19. **Conditions keep fading on the way.** Hot, Cold and Charged are lost with time in the hands, on an imp, in a store and on the station that waits for them; only the station that gave the condition holds it, and only the work on a unit stops its clock: once a job has begun, nothing on the tray fades or sets any more. A material that lost its condition is the plain material again and goes back to its Stand.
20. **Tier VII takes two limits away.** A Sealed material keeps its conditions, so it can travel as far as the team likes. The Frost Stand freezes a liquid into a block that is carried like a solid, fits into a backpack and needs no Phial, until it thaws. A frozen block that is sealed as well never thaws by itself; the Thaw Font turns any frozen liquid back.
21. **Two things must not be neighbours.** Neighbours are stations and stores whose cells share an edge on the building grid. What one station holds never harms itself.
    - A Tainted material or an essence holder beside a Pure one: the Pure one stops being Pure.
    - A Volatile powder beside a lit fire: it bursts.

    Neither happens at once: the endangered unit shows it for a few seconds, and moving either of the two away, or taking the unit into the hands, saves it.
22. **A spilled or dropped Volatile powder bursts.** The burst throws back players and loose items around it. It hurts nobody, and the unit is gone.
23. **A mishap costs time, not rare things.** A set paste or metal is a hard lump that is carried like a solid and softened at the station that made it; a pile is swept up; a tainted liquid is cleaned at the Sky Stand. Only what the workshop can always make again is truly lost: smoke, a faded wisp, a burst unit of powder, a thawed block left on the floor.

### Imps, Links and Stores

24. **An imp has one route:** take from one place, bring to another. It carries one state, the one its first place gives when the route is shown, in that state's vessel. It stays in its void room and never gathers or fights. A Bound Tool works a station; an imp carries between stations.
25. **Where imps come from.** Two come with the first void room, one more with every room bought after it, one with every finished batch contract, in the room whose crate took the last weapon, and the [Void Merchant](../Progression/M_Void_Merchant.md) sometimes sells one. They are spirits looking for work, not something the team makes, so no research is needed.
26. **The Workshop Hall is for hands.** Links, stores and Bound Tools work there too, imps do not. What nobody carries in the hall has to stand next to what it feeds.
27. **A link moves one state one way between two places** and is laid by showing it the first place and then the second, like the route of an imp. Showing the same two places again takes it away:

    | Link | State | Reach | Rule |
    | --- | --- | --- | --- |
    | Channel | Molten | Two places that stand side by side | The metal sets in a longer one |
    | Hopper | Powder | From a Bin or a station into the station beside it | Nothing spills |
    | Pipe | Liquid | Any distance on the same floor | A film of the last liquid stays in it |

28. **Links lie on the floor and block nobody.** Players and imps step over them, and a Pipe finds its own way around what stands there. A Channel or a Hopper falls away when one of its two ends is moved off; a Pipe follows.
29. **A store holds one material,** the one put into it first, until it is empty again. A store keeps a material from setting or spilling, but not from fading: only Sealed does that.
30. **Links and stores come with their state.** They need no research of their own: the first station that makes a state brings what moves it. They are built from the building menu like stations and cost nothing ([M_Station_Building](M_Station_Building.md)).
31. **The supply hatch takes everything.** What a player sends through the hatch of a void room lands on the room's raw shelves, in a store that holds the same material, or on the floor behind the door in its vessel. The way back is through the door, by hand.

## Player Input

Taking a unit from a station or a store fills its vessel, and putting it into one empties it; both are instant interactions ([M_Instant_Interaction](../Interaction/M_Instant_Interaction.md)). A filled vessel is put down like any item. Sweeping a pile into a Sack is a short hold ([M_Continuous_Interaction](../Interaction/M_Continuous_Interaction.md)). Stores are placed on the grid like stations; a link is laid by pressing interact at its first and its second place.

## Tunable Parameters

Values: [Processing › Clocks](../../06_Balancing/Processing.md#clocks), [Processing › Transport](../../06_Balancing/Processing.md#transport). Walking speed and patience of an imp, and the size of the grid: [Void Factory prototype](../../../Development_Phases/Prototype_Void_Factory.md#values).

| Parameter | Meaning |
| --- | --- |
| Set time | How long a paste stays soft in a Pot and a metal molten in a Ladle |
| Ember life | How long an ember lasts in an Ember Pot |
| Fuel | How many jobs a hearth does on one piece of Charcoal, and how long it glows on without one |
| Wisp life | How long a wisp lasts in its Jar |
| Thaw time | How long a frozen block stays solid |
| Store size | How many units a Rack, Lidded Pot, Bin and Tank hold |
| Pipe flow | How fast a unit travels through a Pipe |
| Neighbour time | How long an endangered unit holds out beside its enemy |
| Burst | How far a bursting powder throws things |

## Edge Cases

- A player who is downed or leaves the session drops a filled vessel where they stand: powder falls as a pile, a paste or a molten metal goes on setting where it lies, and a liquid stays in its Phial.
- A vessel that last held something Tainted does not taint the next thing put into it. Only a Pipe remembers.
- An imp whose target is full waits there with its unit; what it holds keeps setting and fading. An imp whose unit has set or faded into something its target refuses puts it down beside the target and goes on.
- A unit that has faded or set while it waited on a tray, so that the station does not take it any more, slides off and lies beside the station. The line goes on with the next one.
- An imp or a link puts a unit whose clock is running onto a station only as the last one of a job, and only if nothing holds the job up. Until then the imp waits, and a link leaves the unit where it was made, where no clock runs.
- A liquid that arrives Tainted at a station that does not take it comes out of the Pipe in a Phial beside the station.
- A station cannot be lifted while something lies on it or runs through its Pipe.

## Feedback

What a vessel holds is seen from outside: the colour and the level in a Phial, the glow in a Ladle, the bulge of a Sack. A material that is about to set, fade or thaw shows it before it happens: a paste skins over, a ladle dims, a wisp thins.

## UI

- [UI_Building_Menu](../../05_UI/Screens/UI_Building_Menu.md): links and stores beside the stations.
- [UI_Interaction_Prompt](../../05_UI/Hud/UI_Interaction_Prompt.md): take, pour, sweep, feed and light.

## Dependencies

- [M_Material_States](M_Material_States.md): the states and the conditions that fade.
- [M_Resource_Processing](M_Resource_Processing.md): the stations a material travels between.
- [M_Carry_Model](../Interaction/M_Carry_Model.md): what a player's hands and backpack hold.
- [M_Station_Building](M_Station_Building.md): placing links and stores on the grid.

## Used By

- [F02_Weapon_Crafting](../../01_Features/F02_Weapon_Crafting.md)

## Open Questions

- Essence has no link. A conduit that carries charge was left out because no recipe moves loose charge; it is the first thing to add if one does.
- Every number of this mechanic is a first guess, and so are the few seconds of rule 21: play decides whether neighbours are a puzzle or a nuisance.
