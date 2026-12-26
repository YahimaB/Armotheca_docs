<!-- File: Art_Direction/02_Locations/<Location>/<ID>_Scene.md -->

# <Place Name>: Scene

> The look of <the place>, for whoever draws, builds or prompts it.
> **Place:** [<Location ID>](../../../GDD/04_Locations/<Location ID>/<Location ID>.md) · **Mobs:** [<ID>_Mobs](<ID>_Mobs.md) · **Props:** [<ID>_Props](<ID>_Props.md) · **Look:** [Style](../../00_Basics/Style.md) · **Building a prompt:** [Prompting §3](../../00_Basics/Prompting.md#3-building-a-prompt)

## In Short

| | |
|---|---|
| **Feeling** | <one line> |
| **World colours** | <three or four materials> |
| **Light** | <main colour `#RRGGBB` and where it comes from> / <counter colour `#RRGGBB`> |
| **Shadows and air** | <shadow colour; what hangs in the air> |
| **The one spectacle** | <one thing> |
| **Must be recognisable** | <four things at most> |

## Prompt Pieces

**`PLACE_<ID>`**

```text
<What the place is built of and what stands in it, without camera, people or mood.>
```

**`LIGHT_<ID>`**

```text
<Main light and its source, counter light, shadow colour, air.>
```

## Key Shots

<!-- One entry per picture, in the labelled sections 2 to 5 of Prompting §3. The text holds only camera, who does what, the key light and the mood; everything else is a <NAME> of another piece. -->

Each shot is the subject of one picture. Replace every `<NAME>` with the piece of that name.

**`SHOT_<ID>_01` <Title>**: <what the picture shows>.

```text
FRAME. <Camera height, lens, what fills which part of the frame.>

<PLACE NAME>. <PLACE_<ID>>

FIGURES. Exactly <n>. <ARTISAN colour> <does something with <NODE_…> or faces <MOB_…>. The moment.>

LIGHT. <LIGHT_<ID>> <The key light of this picture and what it falls on. The mood in one sentence.>
```

## Selected

<!-- Only when pictures are kept. One line on what they are valid for, then the images, each an <img> capped at 400x400. Prompts are in _Concepts/prompts.json. -->
