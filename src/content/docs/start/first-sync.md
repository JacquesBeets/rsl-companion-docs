---
title: Filling your inventory
description: Why the Artifacts tab is empty on a fresh install, and how Sync Gear pulls your whole collection in.
sidebar:
  order: 3
---

A fresh install shows an empty Artifacts tab and a `0` badge in the sidebar. Nothing is
broken — the Companion simply hasn't been given your collection yet.

## Why it starts empty

Raid doesn't keep your gear collection on your PC. The servers send it to the game only
when something actually needs it, and the game forgets it again afterwards. So there's no
file on your disk for the Companion to read — it has to catch the data while the game
holds it.

That's what the sync does, and why it's a deliberate action rather than something that
just happens.

## Run your first sync

1. Make sure **Raid is running and logged in**, and the Companion shows your account name.
2. Open the **Artifacts** tab.
3. Click **↻ Sync Gear**, top right.

The button changes to *syncing…* while it works. It walks your entire owned collection
through the in-game mod — for a large account (around 3,500 pieces) expect roughly
**15 seconds**. Leave the game alone while it runs.

When it finishes you'll see a short flash like `+3512 · −4` next to the button: how many
pieces were added or updated, and how many were dropped because you no longer own them.

![The Artifacts tab after a sync, with the cached count in the header](../../../assets/screenshots/artifacts.jpg)

:::caution[The mod has to be installed]
Sync Gear works through the in-game automation mod. If you skipped that step during
[install](../install/), or the gold *"mod not installed"* banner is showing, sync will
fail. Install the mod and restart Raid first.
:::

## After the first sync

Your inventory is stored locally, so it survives restarts — you don't re-sync every session.

Run **Sync Gear** again when your collection has changed a lot outside the Companion:
a big farming session, a mass sell, or a lot of upgrading. Equipping gear *through* the
Companion keeps itself up to date.

## Where it's stored

Everything lives in `%LOCALAPPDATA%\RaidAutoClicker\`, with the inventory in an
`inventory.db` SQLite file. Nothing is uploaded anywhere — see the [FAQ](../../help/faq/).

## Next

With gear loaded, the [Gear optimizer](../../guides/optimizer/) is the thing most people
came for.
