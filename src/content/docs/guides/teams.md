---
title: Team Builder
description: Optimize several champions at once out of one shared gear pool.
---

The [gear optimizer](../optimizer/) builds one champion at a time, which runs into an
obvious problem: optimize four heroes separately and all four will want the same boots.

**Team Builder** solves that by optimizing a group against a **single shared pool**. Each
champion's gear is removed from the pool before the next is built, so the result is a set
of builds that can all exist at the same time.

## How to use it

1. Choose the champions in the team.
2. Set each one's goals, the same way as in the single-hero optimizer.
3. Put them in the order you want them served — this matters, see below.
4. Run it, then review the builds together.

## Order is a real decision

Champions are built in order, and each takes the best gear still available. Whoever goes
first gets the best of everything.

Lead with the champion whose requirements are hardest — usually the one with a strict speed
tune or accuracy floor. Damage dealers can generally absorb whatever's left; a support who
misses a speed breakpoint by 2 is useless.

## Keeping finished builds safe

Gear-lock champions you've already finished so the team run can't strip them. Locks are set
on the [hero's page](../heroes/) or in the optimizer's **Settings** tab.

## Saving

Team results save as builds you can revisit and re-apply later, so you can compare a
proposed team against what you're running before committing to the swap.

## Applying

Applying equips through the in-game mod, so Raid must be running with the mod installed.
Each piece is verified as it goes and the run stops if something doesn't match, rather
than pressing on with a half-applied team.

## Related

- [Gear optimizer](../optimizer/)
- [Heroes](../heroes/)
