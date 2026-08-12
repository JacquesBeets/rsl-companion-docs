---
title: Sell Files
description: Import a .hsf sell file, review exactly what it would sell, and apply it safely.
---

A **sell file** (`.hsf`) is a set of rules describing which gear is worth keeping. The
Companion imports them, shows you precisely what a file would sell against *your* actual
inventory, and can then sell it in-game.

:::danger[Selling gear cannot be undone]
Always review the evaluation before selling anything. Lock anything you're unsure about
first. Nobody can restore gear you sold by accident.
:::

## Importing

Import an existing `.hsf` file, or start an empty one and build it up. Files can be edited
in the app and exported again.

## Evaluating first

**Evaluation is the whole point of the feature.** Running a file against your inventory
shows exactly which pieces it would sell, before anything is sold.

Read that list properly. A sell file written for a different account at a different stage
of progression will happily throw away gear you need.

## Rules

Rules can match on slot, set, rank, rarity, faction, level and the stats a piece carries,
including requiring that a substat is *absent*. That's enough to express real keep rules —
"keep any Speed boots with a crit-rate substat", "keep everything in these sets".

## Safety nets

Three things protect you, and they're worth using together:

1. **Evaluate before selling.** Always.
2. **Lock gear** you want kept regardless of what a rule says. Locks are respected.
3. **The Recycle Bin** records what was sold, so you can see afterwards what went.

## Selling

Selling happens through the in-game mod, so Raid must be running with the mod installed.
The Companion sells directly rather than clicking through menus, which makes it fast — one
more reason to read the evaluation first.

## A cautious first run

1. Import or write the file.
2. Evaluate it and read every piece on the list.
3. Lock anything on that list you want to keep.
4. Re-evaluate and confirm the list is now correct.
5. Sell.

## Related

- [Artifacts](../artifacts/) — browse, filter and lock gear.
