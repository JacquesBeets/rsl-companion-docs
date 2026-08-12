---
title: Troubleshooting
description: Every banner and error RSL Companion can show, what it means, and how to clear it.
sidebar:
  order: 1
---

Find the message you're seeing. If you can't see a message at all, start with
[the account card says Offline](#the-account-card-says-offline).

## "In-game automation mod not installed"

> ⚙ **In-game automation mod not installed** — Required for equip, Doom Tower, Arena and
> other in-game automations.

The Companion ships with an in-game mod that lets it press buttons inside Raid. It isn't
in your game folder yet.

**Fix:** close Raid, click **Install mod**, then start Raid again.

The mod is bundled with the app — there's nothing extra to download.

### The button says "Close Raid first"

Windows locks the mod's files while the game is running, so they can't be replaced.
Quit Raid completely — check the system tray and Plarium Play, since the game can linger
after the window closes — and the button will enable itself within a few seconds.

## "In-game automation mod update available"

The app updated and now ships a newer mod than the one in your game folder. Features that
drive the game — equipping, Doom Tower, Arena, farming — may misbehave until you update it.

**Fix:** close Raid, click **Update mod**, start Raid again.

## The first Raid launch after installing the mod is very slow

Expected, once. The mod builds a compatibility layer from your own copy of the game the
first time it loads, and that takes a while on a loading screen. It doesn't happen on
later launches.

If it happens on *every* launch, something is deleting that cache — an aggressive
antivirus or cleanup tool is the usual culprit.

## "Raid updated to a version this app doesn't support yet"

> ⚠ **Raid updated to a version this app doesn't support yet (game vX)** — Memory reads
> are offline; inventory, heroes and optimizer data won't refresh.

Plarium shipped a game update that changed Raid's internals in a way this version of the
Companion can't read yet. This is expected occasionally after a patch, and it isn't
something you can fix on your end.

**What still works:** shard-pull tracking and in-game automation keep running through the mod.

**What stops:** live memory reads — inventory, hero data and optimizer refreshes.

**Fix:** wait for an app update, which installs automatically. If the banner shows a
**Restart to update** button, one is already downloaded — click it.

## "Compatibility mode"

> ℹ **Compatibility mode:** game vX is running with the data model from vY.

A milder version of the above. The game updated, and the Companion is reading it using
the previous version's layout. Usually everything works.

**Fix:** none needed. If numbers look wrong, an app update will correct it. Dismiss the
notice with ✕ to hide it for the session.

## The account card says Offline

Work down this list:

1. **Is Raid actually running and logged in?** The Companion reads the live game — it
   can't do anything with the game closed.
2. **Did you approve the admin prompt?** Raid runs elevated, and the Companion must too.
   If you clicked "No" on the UAC prompt, quit from the tray and start it again.
3. **Give it a few seconds.** Attaching isn't instant after either program starts.
4. **Restart in the right order:** quit the Companion from the tray menu, then start it
   with Raid already running.
5. **Check for a banner** at the top of the dashboard — an incompatible game version
   shows as Offline-ish behaviour with an explanation up top.

## The dashboard window is blank or won't open

The dashboard runs inside Microsoft's WebView2 component, which ships with Windows 10
and 11. If it's missing or broken, the app falls back to opening the dashboard in your
normal browser.

**Fix:** install the
[Evergreen WebView2 Runtime](https://developer.microsoft.com/microsoft-edge/webview2/)
(free, from Microsoft) and restart the app. In the meantime you can reach the dashboard
at `http://localhost:9090` in any browser while the app is running.

## Launching the app does nothing

It's already running — RSL Companion allows only one copy at a time. A second launch
focuses the existing window instead of opening another.

Look in the system tray. **Closing the window doesn't quit the app**; it sends it to the
tray so background work continues. Use the tray menu to quit properly.

## Windows shows "Windows protected your PC"

The installer isn't code-signed, so Windows doesn't recognise the publisher. It's not a
detection of anything harmful.

**Fix:** **More info** → **Run anyway**. If you'd like to check the file first, upload it
to [VirusTotal](https://www.virustotal.com/).

## It asks for administrator every launch

Working as intended. Raid runs elevated, and Windows won't let a normal-privilege program
read an elevated one's memory, so the Companion elevates itself each time.

## Artifacts tab is still empty after syncing

1. Confirm the mod is installed — no gold banner at the top.
2. Confirm Raid is running and the account card shows your name.
3. Open **Artifacts** and click **↻ Sync Gear**, then wait — a large account takes
   around 15 seconds and the button reads *syncing…* the whole time.
4. Look for the `+N · −N` flash next to the button when it finishes. If N is 0, the sync
   ran but the game returned nothing — restart Raid and try once more.

See [Filling your inventory](../../start/first-sync/) for the full explanation.

## Raid crashed

First, check free disk space on your `C:` drive. A nearly-full disk causes crashes that
look random and get blamed on everything else.

If it's reproducible — same action, same crash — that's worth reporting. Note what you
were doing and
[open an issue](https://github.com/JacquesBeets/rsl-companion-releases/issues).

## Nothing here matches

Logs live in `%LOCALAPPDATA%\RaidAutoClicker\`. Paste that path into the File Explorer
address bar to get there. Including the relevant log with a bug report makes it far
easier to diagnose.
