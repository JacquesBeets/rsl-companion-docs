---
title: Install RSL Companion
description: Download the installer, get past the Windows SmartScreen warning, approve the admin prompt, and install the in-game mod.
sidebar:
  order: 1
---

Installing takes about five minutes. Three things will ask for your attention along
the way — a SmartScreen warning, a Windows admin prompt, and a request to install the
in-game mod. All three are expected, and each one is explained below.

## Before you start

You need:

- **Windows 10 or 11, 64-bit.**
- **Raid: Shadow Legends installed through Plarium Play.** RSL Companion finds your
  game through Plarium Play's own records. The Steam and mobile versions aren't supported.
- **An account on the PC you can run as administrator.** See [why below](#why-it-asks-for-administrator).

You do *not* need to install .NET, Node, or anything else. Everything ships inside the installer.

## 1. Download the installer

Grab **`RSLCompanion-win-Setup.exe`** from the
[latest release](https://github.com/JacquesBeets/rsl-companion-releases/releases/latest).

That page also offers `RSLCompanion-win-Portable.zip` and a couple of `.nupkg` files.
Ignore those — the `.nupkg` files are what the app uses to update itself, not something
you install by hand.

## 2. Get past the SmartScreen warning

Windows will likely show a blue box saying **"Windows protected your PC"**.

This appears because the installer isn't code-signed — a code-signing certificate is a
paid, per-year business expense. It is not a virus warning, and it doesn't mean Windows
found anything wrong. It means Windows doesn't recognise the publisher.

To continue: click **More info**, then **Run anyway**.

If you'd rather verify the download first, upload it to
[VirusTotal](https://www.virustotal.com/) before running it.

## 3. Let the installer run

There are no options to choose. The installer writes to your user profile
(`%LOCALAPPDATA%\RSLCompanion`), adds a Start Menu entry, and launches the app when it's done.

## 4. Approve the administrator prompt

The first time the app starts, Windows shows a **User Account Control** prompt. Click **Yes**.

### Why it asks for administrator

Raid: Shadow Legends itself runs elevated. To read your account data out of the running
game, RSL Companion has to run at the same privilege level — Windows won't let a normal
program inspect an elevated one. If you decline the prompt, the app closes rather than
running in a state where nothing would work.

You'll see this prompt on every launch. That's normal.

## 5. Install the in-game mod

Once the dashboard opens, you'll probably see a gold banner across the top:

> ⚙ **In-game automation mod not installed**
> Required for equip, Doom Tower, Arena and other in-game automations.

The mod is bundled with the app — nothing extra to download. It's the piece that lets the
Companion press buttons inside Raid: equipping gear, climbing Doom Tower, running Arena
battles, navigating menus.

**Close Raid first**, then click **Install mod**. The mod's files live inside your Raid
folder, and Windows locks them while the game is running. If Raid is open, the button
reads `Close Raid first` and stays disabled until you quit the game.

When it finishes you'll see *"Mod installed — restart Raid to load it."* Start Raid again
and the banner will disappear.

:::note[The first Raid launch after installing is slow]
The mod has to build a compatibility layer from your own copy of the game the first time
it loads. Expect Raid to sit on a loading screen noticeably longer than usual on that one
launch. It's normal, and it doesn't happen again.
:::

## 6. You're in

Leave Raid running and open the dashboard. Head to
[Your first run](../first-run/) for a tour of what you're looking at.

If your Artifacts tab shows nothing, that's expected —
[Filling your inventory](../first-sync/) explains why.

## If something went wrong

See [Troubleshooting](../../help/troubleshooting/), which lists every banner and error
message the app can show, and how to clear each one.
