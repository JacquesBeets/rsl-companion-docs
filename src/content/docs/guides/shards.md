---
title: Shard Tracker
description: Live pull tracking with per-shard mercy gauges and a full pull history.
---

**Shard Tracker** records your summons as you pull them and keeps your mercy counters, so
you know where you stand before committing to a session. It's marked **LIVE** in the
sidebar because it updates while you pull, not after the fact.

![The Shard Tracker, showing totals, per-shard mercy gauges and recent pulls](../../../assets/screenshots/shard-tracker.jpg)

## The summary row

Four tiles across the top: **Total pulls** all-time, **Shards on hand** across every type,
**Legendary pulls** in the last ten summons, and **Tracker status** with the time of the
last poll.

If the status tile isn't showing **Live**, the tracker isn't receiving pulls — check that
Raid is running and the account card at the bottom of the sidebar shows your name.

## Mercy gauges

Each shard type — Mystery, Ancient, Void, Sacred, Primal — gets its own panel showing
pulls all-time, how many you own, and a dial per rarity threshold that can trigger mercy.

Each dial reads as `current / mercy` with the percentage underneath, so `176 / 200` at
88.0% means 24 more Ancient pulls to guaranteed Legendary. Rarities below the mercy
threshold are marked **fixed** with their flat published rate.

Mystery shards show *"No mercy. No published rates."* because they genuinely have neither.

## Correcting mercy

If you pulled on this account before installing the Companion, its starting counts can't
be known. Set them by hand once and the tracker stays correct from there. Correct a value
whenever you learn the true number — nothing else needs adjusting afterwards.

## Recent pulls

A running log of individual summons: time, shard type, rarity and champion. Useful for
settling what a session actually produced, rather than what it felt like.

## It keeps working during game updates

Shard tracking runs through the in-game mod rather than memory reading, so it survives the
periods after a Raid update when the memory side is temporarily offline. If you're seeing
the *"version this app doesn't support yet"* banner, your pulls are still being recorded.

## Related

- [Heroes](../heroes/) — where the champions you pull turn up.
- [Troubleshooting](../../help/troubleshooting/)
