---
title: Updating & uninstalling
description: How RSL Companion updates itself, how to keep the in-game mod in step, and how to remove it cleanly.
sidebar:
  order: 3
---

## How updates work

RSL Companion updates itself. It checks GitHub for new releases in the background,
downloads them quietly, and applies them the next time you restart the app.

You'll know an update is waiting when:

- the sidebar version reads **"update ready"**, or
- a banner offers a **Restart to update** button.

Nothing is forced on you mid-session. Restart when it suits you.

## After an app update: check the mod

App updates sometimes ship a newer in-game mod. When that happens you'll see:

> ⚙ **In-game automation mod update available**

Close Raid, click **Update mod**, and start the game again. Until you do, features that
drive the game directly may misbehave.

## Reinstalling by hand

You don't normally need to, but running the latest
[`RSLCompanion-win-Setup.exe`](https://github.com/JacquesBeets/rsl-companion-releases/releases/latest)
over an existing install works fine and keeps your data.

## Uninstalling

RSL Companion appears in **Settings → Apps → Installed apps** in Windows. Remove it there.

Two things are left behind deliberately, so a reinstall doesn't start from nothing:

**Your data** — `%LOCALAPPDATA%\RaidAutoClicker\`, holding your inventory, builds and
sell files. Delete that folder if you want it gone.

**The in-game mod** — it lives in your Raid folder, not in the app's. To remove it,
close Raid and delete these from the game's install directory:

- `winhttp.dll`
- `doorstop_config.ini`
- `.doorstop_version`
- the `BepInEx` folder
- the `dotnet` folder

:::caution
Only delete those if you don't use other Raid mods — several tools share BepInEx, and
removing it takes them out too.
:::

If you'd rather not pick through it, Plarium Play's **Repair** on Raid restores the game
to a clean state and strips the mod out along the way.
