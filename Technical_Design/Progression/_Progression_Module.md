---
id: _Progression_Module
type: module
module: Progression
namespace: Armotheca.Progression
status: Draft
---

# Progression Module

> **Design:** [_Progression_System](../../GDD/02_Systems/Progression/_Progression_System.md) · **Map:** [_Module_Map](../_Module_Map.md) · **Overview:** [Technical Overview](../Technical_Overview.md)

**Contents:** [Scope](#scope) · [Architecture](#architecture--implementation-approaches) · [The Treasury](#the-treasury) · [Networking](#networking) · [Events](#events) · [Reference Code](#unity-c-reference-code) · [Testing Notes](#testing-notes) · [Waits for Later Steps](#waits-for-later-steps)

The module came back early, by the owner's decision of 2026-12-31, with one thing in it: the treasury, which Orders pays into. Since step 10 Building takes from it.

## Scope

| GDD doc | Implemented in |
| --- | --- |
| [M_Currencies](../../GDD/02_Systems/Progression/M_Currencies.md) | [The Treasury](#the-treasury) |

---

## Architecture & Implementation Approaches

### Selected: Approach E — A treasury of its own below the features

**Key statements**
- `Treasury` holds what the team has, and nothing else. It is one networked object of the session's scene.
- It is in layer L2, below Orders and everything that will sell something, so all of them reference it and none of them knows the others.
- It says nothing about what it was paid for: a letter knows that, and tells it itself ([_Orders_Module › Events](../Orders/_Orders_Module.md#events)).

**Key decisions**
- Gold and reputation are two numbers with one rule, so they need no model of their own beside the component.
- They are plain numbers, which the save can take later as they are.

### Rejected

- **The treasury inside Orders until step 14:** whatever sells something would have to know the letters, and it would have to move out again.
- **Approach D of `master`,** one manager for the wallet, the doors, the statistics of the campaign and a part of the save: four jobs. Each of the other three returns with its system.

---

## The Treasury

- **`Gold` and `Reputation`** are read by every peer.
- **`Earn(gold, reputation)`** is for the host, and so is **`LoseReputation(reputation)`**, which takes no more than there is and says how much that was. **`TrySpend(gold)`** takes gold where there is enough and says whether it did; what is given back is earned again.
- **It is registered** in the session scope by `ProgressionSessionInstaller`, as an object that is placed in the scene ([Dependency_Injection › Scopes](../Core/Dependency_Injection.md#scopes)). It stands in `Workshop` on the object `Team`, beside the letters.

---

## Networking

- **Authority:** the host. No client asks for anything here.
- **Replicated state:** both numbers, each as a `SyncVar`. A late joiner gets them with the object.

---

## Events

| Event | Raised when | Consumed by |
| --- | --- | --- |
| `Treasury.OnChanged` | One of the numbers is another one, on every peer | The treasury on the HUD and the header of the letter board ([_UI_Module › Treasury](../UI/_UI_Module.md#treasury)) |

---

## Unity C# Reference Code

No other module implements or derives from a type of this one, so nothing is listed. The files, with their path from `Assets/_Project/Scripts`:

| File | What it holds |
| --- | --- |
| `Progression/Runtime/Treasury.cs` | The gold and the reputation of the team |
| `Progression/ProgressionSessionInstaller.cs` | Registers in the session scope: `Treasury` |
| `Progression/Armotheca.Progression.asmdef` | The assembly of the module; references Core, PurrNet and VContainer |

---

## Testing Notes

- With the letters that pay into it: [_Orders_Module › Testing Notes](../Orders/_Orders_Module.md#testing-notes).

---

## Waits for Later Steps

What `master` holds of the module and this branch does not ([Rebuild_Plan](../../Development_Phases/Rebuild_Plan.md#the-order)).

- **Research and the armoury, the catalysts, saving:** with step 14.
- **Statistics of the campaign:** with Endgame, which shows them.
