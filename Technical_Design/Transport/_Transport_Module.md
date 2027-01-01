---
id: _Transport_Module
type: module
module: Transport
namespace: Armotheca.Transport
status: Draft
---

# Transport Module

> **Design:** [_Transport_System](../../GDD/02_Systems/Transport/_Transport_System.md) · **Map:** [_Module_Map](../_Module_Map.md) · **Overview:** [Technical Overview](../Technical_Overview.md)

**Contents:** [Scope](#scope) · [The Helpers Mode](#the-helpers-mode) · [Seats and Perches](#seats-and-perches) · [Lines](#lines) · [Sending](#sending) · [The View](#the-view) · [Reference Code](#unity-c-reference-code)

## Scope

| GDD doc | Implemented in |
| --- | --- |
| [M_Helpers](../../GDD/02_Systems/Transport/M_Helpers.md) | [The Helpers Mode](#the-helpers-mode), [Seats and Perches](#seats-and-perches); how helpers are made: [_Processing_Module › Works](../Processing/_Processing_Module.md#works); what an imp does: [_Processing_Module › Imps](../Processing/_Processing_Module.md#imps) |
| [M_Material_Transport](../../GDD/02_Systems/Transport/M_Material_Transport.md) | [Lines](#lines), [Sending](#sending) |
| [UI_Lines](../../GDD/05_UI/World/UI_Lines.md) | [The View](#the-view) |

---

## The Helpers Mode

Design: [M_Helpers › The Helpers Mode](../../GDD/02_Systems/Transport/M_Helpers.md#the-helpers-mode).

- **`HelperTender`** is the mode: a state of the local player alone, which the building menu begins and the building button ends. It gives the three inputs the targets of the layer `Helper` ([_Interaction_Module › Focus](../Interaction/_Interaction_Module.md#focus)).
- **It never runs together with the `PiecePlacer`:** the one that begins last ends the other, because both set the one focus there is.
- **`HelperTarget`** is what a player finds then: a networked component on a child of every piece, with a trigger of the size of the piece. Setting and taking off are options that the host carries out like those of any target.
- **`HelperOptions`** writes them from the backpack and the places here, from replicated slots only, and moves the helpers with `InventoryTransfer`. Each place has an option of its own for taking off, so of two players who do it at once neither gets another helper than the one they saw.

---

## Seats and Perches

- **A helper that sits is a unit in an inventory of the piece,** one in each slot. So it is replicated, moved, seen and dropped like any other unit, and nobody asks where it went.
- **The seat of an imp** belongs to the station ([_Processing_Module › Imps](../Processing/_Processing_Module.md#imps)).

---

## Lines

Not built yet: part 2 of the step.

---

## Sending

Not built yet: parts 2 and 3 of the step.

---

## The View

Not built yet: part 2 of the step.

---

## Unity C# Reference Code

No other module implements or derives from a type of this one, so nothing is listed. The files, with their path from `Assets/_Project/Scripts`:

| File | What it holds |
| --- | --- |
| `Transport/Runtime/HelperTender.cs` | The local player in the helpers mode |
| `Transport/Runtime/HelperTarget.cs` | What a player finds of a piece in it |
| `Transport/Runtime/HelperOptions.cs` | What can be done with the helpers there, and the host's side of it |
| `Transport/TransportPlayerInstaller.cs` | Registers in the local player scope: `HelperTender` |
| `Transport/Armotheca.Transport.asmdef` | The assembly of the module |
| `DevTools/Transport/HelperSteps.cs` | For the tests and the bot: setting and taking off by key press |
