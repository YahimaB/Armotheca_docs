---
id: UI_Merchant_Marker
type: ui
category: World
status: Draft
---

# Merchant Marker

> **Flow:** [_UI_Flow](../_UI_Flow.md) · **Technical:** [_UI_Module › Merchant](../../../Technical_Design/UI/_UI_Module.md#merchant)

## Purpose

Tells from afar where the stall is and when new goods come. It floats above the [E_Void_Merchant](../../03_Entities/Props/Interactive/E_Void_Merchant/E_Void_Merchant.md) and always faces the viewer.

## Elements

| Element | Type | Shows | Data source |
| --- | --- | --- | --- |
| `Title` | Title | "Void Merchant" | |
| `Time_Value` | Value | How long until new goods come: `New goods in 04:20` | [M_Void_Merchant › New Goods](../../02_Systems/Progression/M_Void_Merchant.md#new-goods) |
| `Gift_Value` | Value, only while there is one | That a free bundle lies there | [M_Void_Merchant › A Free Bundle](../../02_Systems/Progression/M_Void_Merchant.md#a-free-bundle) |

## Used By

- [E_Void_Merchant](../../03_Entities/Props/Interactive/E_Void_Merchant/E_Void_Merchant.md), [M_Void_Merchant](../../02_Systems/Progression/M_Void_Merchant.md)
