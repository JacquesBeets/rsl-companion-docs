---
title: Sell Files
description: Import a .hsf sell file, review the rules, and apply it safely with a Recycle Bin behind you.
---

A **sell file** (`.hsf`) is an ordered list of rules describing which gear to keep and
which to sell. The Companion imports them, lets you edit the rules, shows what they'd do
against *your* inventory, and can then sell in-game.

:::danger[Selling gear cannot be undone]
Review before you apply. Lock anything you're unsure about first. Nobody can restore gear
you sold by accident.
:::

![The Sell Files tab, showing a compiled file's rule list](../../../assets/screenshots/sell-files.jpg)

## Your files

The left column lists every sell file, each showing its rule count and whether it's
**global** (shared across accounts) or tied to one account. Files with thousands of rules
are normal — the ready-made community files are large.

**+ Import** brings in an existing `.hsf`; **+ New** starts an empty one.

## Reading the rules

Rules are numbered and evaluated **in order**, each tagged **KEEP** or **SELL**:

```
#0  KEEP  L:any
#1  SELL  Helmet/Weapon/Shield/Gloves/Chest/Boots/Ring/Amulet/Banner · sets:78
#2  SELL  Helmet/Weapon/Shield/… · L≥4 · sets:78
```

Order is everything. A broad KEEP near the top protects gear from every SELL rule below
it, which is exactly how you build a safety net into a file rather than bolting one on.

Each row has an **ON** toggle, so a rule can be disabled without deleting it — the
fastest way to test what a single rule is responsible for.

**+ Add rule** appends a new one.

## Applying

**Apply** runs the file against your inventory. **Save** keeps your edits; **Export**
writes the file back out as `.hsf` to share.

Selling happens directly through the in-game mod rather than by clicking through menus,
which makes it fast — one more reason to be sure before you press it. Raid must be running
with the mod installed.

## Safety nets

Three, and they work best together:

1. **Lock gear** you want kept regardless of any rule. Locks are respected. Lock from the
   [Artifacts](../artifacts/) tab.
2. **Disable rules** you're unsure about with the ON toggle rather than deleting them.
3. **The Recycle Bin** records what was sold, so a run can be reviewed afterwards.

## A cautious first run

1. Import the file and read the rules top to bottom.
2. Disable anything you don't understand.
3. Lock the gear you know you want to keep.
4. Apply.
5. Check the Recycle Bin and the **Recently Sold** tab under Artifacts.

:::tip[Ready-made files are written for someone else's account]
A file written for an endgame account will sell gear a mid-game account still needs. Treat
an imported file as a starting point, not an authority.
:::

## Related

- [Artifacts](../artifacts/) — lock gear, and review Recently Sold.
