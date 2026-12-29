# Items

> The look of what players craft and carry, for whoever draws, models or prompts it.
> **Entities:** [_Item_List](../../GDD/03_Entities/Items/_Item_List.md) · **Assembly:** [M_Assembly](../../GDD/02_Systems/Crafting/M_Assembly.md) · **Look and tiers:** [Style §2](../00_Basics/Style.md#2-target-look) · **Budgets:** [3D Modeling Guidelines](../../Guidelines/Modeling_Guidelines.md)

All items are Hand tier, seen up close on the bench, on a station and on the floor.

## Weapon Components

A weapon is built in game from one foundation and one payload, so every part must fit every compatible counterpart.

| Weapon | Total length (foundation + payload) |
|---|---|
| Sword | 1.0 – 1.2 m |
| Wand | 0.35 – 0.45 m |
| Staff | 1.6 – 1.8 m |

- **Look:** the material of a part reads from colour, silhouette and finish (iron vs star metal blade, oak vs bog-wood shaft). The Element comes from a treatment and fades ([M_Weapon_Modifiers](../../GDD/02_Systems/Crafting/M_Weapon_Modifiers.md)); it shows through the emissive core or blade accents, in the [element colours](../00_Basics/Colour_and_Light.md#3-element-colours).
- **Model must have:**
  - Every foundation contains an empty named `Socket_Payload` at the connection point, with its Y axis pointing along the weapon.
  - Every payload has its pivot at its own connection point, oriented the same way, so it snaps onto `Socket_Payload` without offsets.
  - Connection areas use a standard connector size per weapon type: a hilt collar and blade tang, or a shaft tip and core cradle, that match across all materials.
  - Quality tiers are not modelled; the Flawless glow is VFX ([M_Quality](../../GDD/02_Systems/Crafting/M_Quality.md)).

## Not Described Yet

Finished weapons, raw materials and catalysts have no look of their own here. A catalyst is described with the guardian that carries it, in that realm's Mobs doc.
