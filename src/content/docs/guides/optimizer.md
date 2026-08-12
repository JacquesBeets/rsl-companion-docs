---
title: Gear optimizer
description: Find the best gear for one hero — Priority and Damage modes, set requirements, glyphs, and the settings that matter.
---

The optimizer searches your whole collection for the best gear combination for one hero.
It lives inside a hero's page: open **Heroes**, pick a champion, and use the optimize panel.

You need gear loaded first — see [Filling your inventory](../../start/first-sync/).

## The four tabs

| Tab | What it controls |
| --- | --- |
| **Goals** | What you're optimizing for — the important one. |
| **Sets** | Which gear sets the build must include. |
| **Glyphs** | Glyph upgrades to assume when scoring. |
| **Settings** | Which gear it may use, and how hard it searches. |

## Goals: Priority or Damage

Goals opens with a mode switch. These are two genuinely different objectives, not presets.

### Priority mode

Give each stat a priority level from **0 to 6**, where **6 is the highest** and **0 means
ignore it**. Ties are fine — several stats can sit at 6.

Alongside priorities you can set hard bounds:

- **Min** — a floor the build must reach. Use it for real breakpoints: a speed tune, an
  accuracy requirement for a dungeon, a survivability floor.
- **Max** — a cap. Useful when you want a speed breakpoint rather than as much speed as
  possible.

:::tip[Minimums are commitments]
A Min is a hard requirement — builds that miss it are thrown away. Stack several
aggressive minimums and you can rule out every build you own. If results come back empty
or poor, relax the minimums before anything else.
:::

### Damage mode

Damage mode maximizes **expected per-hit damage** instead of weighing stats by hand. The
priority column disappears; a dropdown picks which ability the damage should be calculated
from, and the optimizer works out which stat that ability actually scales off.

It also makes some decisions for you:

- Crit Rate is seeded to a 100% minimum — lower it deliberately if you want to.
- Crit Damage and the ability's scaling stat are pushed hard.
- Damage sets are preferred.

You can still set Min and Max floors underneath, which is how you keep a damage build fast
enough or alive enough to matter.

**Use Priority** for support, tanks, and anything with a speed tune.
**Use Damage** for nukers, where "more damage" genuinely is the goal.

## Sets

Require specific sets, grouped by how many pieces they need — **2-Piece**, **4-Piece**,
**9-Piece** and **Accessory Sets**.

Every requirement you add narrows the search. Asking for a set you own three good pieces
of will produce a worse build than leaving it open, because the optimizer is forced to use
those pieces whatever else it costs.

## Glyphs

Tell the optimizer to score gear as though chosen glyph upgrades were applied, so you can
see what a piece would be worth after investment rather than only as it stands today.

## Settings

| Setting | What it does |
| --- | --- |
| **Minimum level** | Ignore gear below a given upgrade level. Raising this cuts noise dramatically. |
| **Result diversity** | How different the returned builds must be from one another. Low gives near-identical variations; higher gives genuinely different options. |
| **Include gear on other heroes** | Let it take gear off your other champions. Off = only unequipped gear. |
| **Gear-locked champions** | Heroes it must never strip. Lock the ones you don't want touched. |
| **Include equipped artifacts** | Whether the hero's current gear is a candidate. |
| **Stay near minimums** | Prefer builds that just clear your floors rather than overshooting, freeing better pieces for other heroes. |
| **Treat artifacts as max ascended** | Score gear as if fully ascended — for planning what to invest in. |
| **Search depth** | How hard it looks. Deeper is slower and usually better. |
| **Hardware** | CPU or GPU. GPU is much faster if you have a supported card. |

## A workable first run

1. Turn **Include gear on other heroes** off. See what you can build from spare gear.
2. Set **Minimum level** to something sensible so junk doesn't slow the search.
3. Pick **Priority** mode and set two or three stats that genuinely matter. Don't set
   everything to 6 — that's the same as setting nothing.
4. Add Mins only for real breakpoints.
5. Run it, then loosen one constraint at a time if the results disappoint.

## Applying a build

Results come back as cards you can compare. Applying one equips the gear through the
in-game mod, so **Raid must be running** and the mod must be installed.

The Companion verifies each piece as it goes and stops if something doesn't match rather
than pressing on — a stopped equip is a safety feature, not a failure.

:::caution[Clear any unclaimed battle rewards first]
An unclaimed background battle result blocks equipping. If an equip won't start, jump into
Raid, dismiss anything waiting for you, and try again.
:::

## Related

- [Team Builder](../teams/) — optimize several heroes from one shared pool.
- [Artifacts](../artifacts/) — browse and filter the gear it's choosing from.
