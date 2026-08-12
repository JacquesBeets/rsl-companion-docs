---
title: Gear optimizer
description: Find the best gear for one champion — Priority and Damage modes, set requirements, glyphs, and the settings that matter.
---

The optimizer searches your whole collection for the best gear combination for one
champion. It lives inside a champion's page: open **Heroes**, pick a champion, then
**Optimize Gear**.

You need gear loaded first — see [Filling your inventory](../../start/first-sync/).

## The four tabs

| Tab | What it controls |
| --- | --- |
| **Goals** | What you're optimizing for — the important one. |
| **Sets** | Which gear sets the build must include. |
| **Glyphs** | Glyph upgrades to assume when scoring. |
| **Settings** | Which gear it may use, and how hard it searches. |

## Goals: Priority or Damage

![The optimizer's Goals tab in Priority mode](../../../assets/screenshots/optimizer-goals.jpg)

Goals opens with a mode switch. These are two genuinely different objectives, not presets.

### Priority mode

Give each stat a priority level from **0 to 6**, where **6 is the highest** and **0 means
ignored**. Ties are fine — several stats can sit at 6.

Alongside priorities, two columns set hard bounds:

- **Min** — a floor the build must reach. Use it for real breakpoints: a speed tune, an
  accuracy requirement, a survivability floor.
- **Max** — a cap, for when you want to *hit* a speed breakpoint rather than exceed it.

:::tip[Minimums are commitments]
A Min is a hard requirement — builds that miss it are discarded. Stack several aggressive
minimums and you can rule out every build you own. If results come back empty or poor,
relax the minimums before changing anything else.
:::

### Damage mode

Damage mode maximizes **expected per-hit damage** instead of you weighing stats by hand.
The priority column disappears and an ability dropdown appears: pick the ability, and the
optimizer works out which stat its damage actually scales off.

It also makes some decisions for you:

- Crit Rate is seeded to a 100% minimum — lower it deliberately if you want to.
- Crit Damage and the ability's scaling stat are pushed hard.
- Damage sets are preferred.

You can still set Min and Max floors underneath, which is how you keep a damage build fast
enough or alive enough to matter.

**Use Priority** for supports, tanks, and anything with a speed tune.
**Use Damage** for nukers, where "more damage" genuinely is the goal.

## Sets

Require specific sets, grouped by how many pieces they need — **2-Piece**, **4-Piece**,
**9-Piece** and **Accessory Sets**.

Every requirement narrows the search. Asking for a set you own three good pieces of will
produce a worse build than leaving it open, because the optimizer is forced to use those
pieces whatever else it costs.

## Glyphs

Score gear as though chosen glyph upgrades were applied, so you can see what a piece would
be worth after investment rather than only as it stands today.

## Settings

![The optimizer's Settings tab](../../../assets/screenshots/optimizer-settings.jpg)

| Setting | What it does |
| --- | --- |
| **Minimum level** | Only consider gear at this upgrade level or higher — `All`, `+4`, `+8`, `+12`, `+16`. Raising it cuts noise dramatically. |
| **Result diversity** | `1`–`4`: how many artifacts each returned build must differ by. Higher gives genuinely different options instead of near-identical variations. |
| **Include gear on other heroes** | Off = exclude gear currently equipped on your other champions. Gear-locked champions are always excluded regardless. |
| **Gear-locked champions** | The list of champions whose gear is never borrowed, each with an **Unlock** button. |
| **Include equipped artifacts** | Off = ignore this champion's own current gear and build from the rest. |
| **Stay near minimums** | On = sit on your Min floors and pour the spare into priority stats. Off = let "free" stats run above their Min, for extra survivability. |
| **Treat artifacts as max level (+16)** | Projects each piece's **main** stat to +16 so you can see its potential. Substats are left unchanged. |
| **Treat artifacts as max ascended** | Projects the ascension (aether) bonus to the piece's rarity max. |
| **Search depth** | `Auto`, `Shallow`, `Medium`, `Deep`, `Exhaustive` — widest search is heaviest. |
| **Hardware** | Which processor runs the search. |

:::note[The two "max" projections are planning tools]
*Max level* and *max ascended* show you what gear **could** become, not what it is. Builds
found with them on assume investment you haven't made yet.
:::

### Hardware

The optimizer uses your GPU when one is available and falls back to the CPU on its own if
the GPU search can't start — a build is never lost to a hardware problem. Change the
default under **Settings** in the sidebar, which applies to every champion.

## A workable first run

1. Turn **Include gear on other heroes** off. See what you can build from spare gear.
2. Set **Minimum level** so junk doesn't slow the search.
3. Pick **Priority** mode and set two or three stats that genuinely matter. Don't set
   everything to 6 — that's the same as setting nothing.
4. Add Mins only for real breakpoints.
5. Run it, then loosen one constraint at a time if the results disappoint.

## Applying a build

Results come back as cards you can compare. Applying one equips the gear through the
in-game mod, so **Raid must be running** with the mod installed.

The Companion verifies each piece as it goes and stops if something doesn't match rather
than pressing on — a stopped equip is a safety feature, not a failure.

:::caution[Clear any unclaimed battle rewards first]
An unclaimed background battle result blocks equipping. If an equip won't start, jump into
Raid, dismiss anything waiting for you, and try again.
:::

## Related

- [Heroes](../heroes/) — gear locks and champion detail.
- [Team Builder](../teams/) — save the finished team.
- [Artifacts](../artifacts/) — browse the gear it's choosing from.
