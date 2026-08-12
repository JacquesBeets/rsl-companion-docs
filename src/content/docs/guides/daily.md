---
title: Daily Routine
description: Chain Doom Tower, Arena, dungeon and campaign automations into one Master Run.
---

**Daily Routine** is where the long-running automations live — Doom Tower, Arena, Iron
Twins, the boss farms — either run individually or chained together as one **Master Run**.

Two tabs: **Manual** for the automations themselves, and **Today's Quests** for what the
game is asking of you today.

![The Daily Routine tab, showing Master Run and the individual automation cards](../../../assets/screenshots/daily-routine.jpg)

Everything here needs **Raid running with the in-game mod installed**.

## Master Run

Master Run chains the automations you tick into a single sequence and **resets to Bastion
between every step**, so each one starts from a known place instead of wherever the last
one finished.

Tick the automations you want, then **Run all**. Ten are available:

| | |
| --- | --- |
| Iron Twins Farm | Doom Tower Climb |
| Farm Campaign | Doom Tower Boss |
| Dungeon Farm | Doom Tower Boss Farm |
| Arena Play (Classic) | Sand Devil Farm |
| Tag Team Arena (3v3) | Phantom Shogun Farm |

Each step shows its own state as the run progresses — **Pending**, **Done**, or
**Errored** with a short reason, such as *"Multi-battle start failed"* or *"No matches
completed"*. A failed step doesn't hide itself; it stays on screen with the reason
attached.

The **Run log** on the right narrates what's happening in real time — which team was
equipped, which dialogs were dismissed, which view was opened.

## Running one automation on its own

Below Master Run, each automation has its own card with a **Run** button, a team picker,
and a plain description of exactly what it will do. Worth reading once before you trust it
with your keys:

**Doom Tower Climb** — spends gold keys climbing Hard floors, falling through to Normal
once Hard is fully cleared this cycle. Stops at the next boss floor or on a loss. An
**Override floor** box lets you force a starting floor instead of the detected one.

**Doom Tower Boss** — clears the next unlocked boss floor with a gold key as a single
auto-battle. Tries Hard first, falls back to Normal. Because the rotation changes, this
card takes **a team per boss** — Bommal, Borgoth, Griffon, Astaranyx — each with its floor
tiers listed.

**Doom Tower Boss Farm** — silver-key farms a rotation boss at its highest unlocked Hard
floor. Pick the boss and the team. Stops on a loss.

**Iron Twins Farm** — auto-farms the highest unlocked Iron Twins Fortress stage using your
daily keys via Multi Battle. Stops on a loss or when the keys run out.

Cards that don't have a team assigned fight with whatever the champions are currently
wearing.

## Teams come from Team Builder

Every team dropdown here is populated from your saved teams. Build them in
[Team Builder](../teams/) first — an automation with no team assigned uses the current
in-game setup, which is rarely what you want for a boss.

## What stops a run

- A team losing a battle
- Running out of energy or keys
- An unclaimed reward or open dialog in-game
- Cancelling from the dashboard

Cancelling stops anything further from starting. A battle already running inside Raid
plays out on its own.

## Good practice

- Gear and save your teams first.
- Run each automation individually once before adding it to Master Run, so you learn where
  it stops and why.
- Watch the run log the first few times.
- Check [PVE Records](../pve-records/) afterwards for what actually happened.

## Related

- [Manual Farm](../farm/) — campaign food levelling and dungeon loot runs.
- [Team Builder](../teams/) — the teams these automations use.
