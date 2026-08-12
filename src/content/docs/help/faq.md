---
title: FAQ
description: Common questions about safety, data, accounts and requirements.
sidebar:
  order: 2
---

## Is it safe to use? Could my account be banned?

RSL Companion reads Raid's memory and drives the game's own interface. Plarium's terms of
service do not permit third-party tools of this kind, so **there is real risk and it can't
be argued away**. Nobody can promise you won't be actioned.

Use it with that understood. If your account matters to you a great deal, that's a genuine
reason not to use tools like this one — including this one.

## Does it send my data anywhere?

No. Everything stays on your PC, in `%LOCALAPPDATA%\RaidAutoClicker\`. There's no account
to create, no telemetry, and no server to sync to.

The only outbound connections are to GitHub, to check for and download app updates.

## Do I need my Plarium password?

No, and you should never enter it anywhere in the Companion. It reads the game you're
already logged into. It has no login screen.

## Where is my data stored?

All of it is under `%LOCALAPPDATA%\RaidAutoClicker\`:

- `inventory.db` — your gear, heroes, builds and sell files (SQLite)
- log files, useful when reporting a problem
- cached game data, rebuilt automatically when Raid updates

## Does it work with the Steam or mobile version?

No. RSL Companion finds your game through **Plarium Play**, and works with that
installation only.

## Can I run more than one account?

The data layer keeps accounts separate — everything is stored against the account it came
from, so switching accounts doesn't mix inventories. Running several accounts *at the same
time* isn't supported yet.

## Do I have to keep Raid open?

Yes for anything live: syncing gear, reading heroes, and every automation. Already-synced
data stays browsable with the game closed.

## Does it play the game for me while I'm away?

It automates specific tasks you start — farming a stage, climbing Doom Tower, running
Arena. It's not an unattended bot that plays your account indefinitely, and automations
run one at a time, each verifying the previous finished.

## Why does it need administrator rights?

Raid runs elevated. Windows won't let a normal-privilege program read an elevated one's
memory, so the Companion has to match it. See
[Troubleshooting](../troubleshooting/#it-asks-for-administrator-every-launch).

## Will it keep working after a Raid update?

Usually. Game updates sometimes break the memory-reading side until a new app version
ships — you'll see a banner explaining exactly what stopped working. In-game automation
generally keeps running through those periods. See
[Troubleshooting](../troubleshooting/#raid-updated-to-a-version-this-app-doesnt-support-yet).

## Is it free? Is the source available?

The app is free. The source repository is private; releases are published openly at
[rsl-companion-releases](https://github.com/JacquesBeets/rsl-companion-releases).

## How do I uninstall it?

See [Updating & uninstalling](../updating/).
