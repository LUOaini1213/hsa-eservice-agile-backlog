# Release plan and forecast

> **This is a forecast, not a record.** No team exists, no sprint has been run and no velocity has been measured. The numbers below come from the story-point estimates in `backlog/stories.yaml` divided by an *assumed* velocity range in `release/assumptions.yaml`. They are here to show how a release plan is built and how it should be re-forecast, not to promise dates.

## How the plan is built

1. **Releases are slices across the story map**, not columns: R1 already covers every backbone step P1 needs, thinly (see [story map](../backlog/story-map.md)).
2. **Must-haves go in R1.** The backlog lint fails if a Must story is planned later, or if any story depends on a story planned in a later release.
3. **Within a release, order is by WSJF** (cost of delay divided by size), adjusted so a story never precedes a same-release story it depends on. At the likely velocity of 11 points, the first R1 sprint would pull S-01 (fix the dead links), S-17 (SHARE access steps), S-04 (risk class) and S-27 (link monitoring), 9 points, plus S-07 (2) if the team is confident. S-19, the forfeiture warning, has the third-highest WSJF in R1 but waits for S-11, the route story it attaches to.
4. **Forecast = cumulative points / velocity**, rounded up to whole sprints, for a low, likely and high velocity. The spread is the message: one number would hide the uncertainty. Points are treated as divisible between sprints; a plan that must finish whole stories inside each sprint can need more sprints than shown, most of all at the low velocity.

## Forecast

<!-- GENERATED:START -->
| Release | Goal | Points | Cumulative | Sprints at 14 / 11 / 8 pts | Weeks (likely) |
|---|---|---:|---:|---|---:|
| **R1** MVP: one-page answer for Class B market entry | P1 can find licences, route, fees, documents and access steps on one page, with the risky immediate-route choice guarded. | 46 | 46 | 4 / 5 / 6 | 10 |
| **R2** All risk classes, trust and take-away | Every class B-D and non-supplying company gets a cited, printable answer, and the rules have one maintained source. | 36 | 82 | 6 / 8 / 11 | 16 |
| **R3** Adverse event reporting online | Dealers file mandatory reports through a tracked online form instead of an emailed Word file. | 25 | 107 | 8 / 10 / 14 | 20 |

Not planned (Won't this time): 13 points (S-25, needs a discovery spike with SHARE's owners).

Stories per release, in backlog order:

- **R1**: S-01 (2), S-17 (1), S-04 (3), S-27 (3), S-07 (2), S-10 (3), S-03 (5), S-05 (5), S-11 (8), S-19 (2), S-18 (3), S-14 (3), S-15 (3), S-09 (3)
- **R2**: S-02 (1), S-08 (1), S-20 (2), S-06 (1), S-16 (2), S-22 (1), S-12 (5), S-21 (3), S-13 (5), S-26 (8), S-28 (5), S-23 (2)
- **R3**: S-33 (1), S-32 (1), S-29 (8), S-30 (3), S-34 (2), S-31 (5), S-24 (5)
<!-- GENERATED:END -->

![Forecast burn-up chart](burnup-forecast.png)

The shaded band is the range between the low and high assumed velocities; the dashed line is the likely velocity; the flat line is the planned scope. It is a **burn-up**, not a burn-down, so scope changes would show as the scope line moving, rather than being hidden inside a falling line.

## Assumptions to replace with evidence

| Assumption | Value used | How to replace it |
|---|---|---|
| Sprint length | 2 weeks | Agree in the inception workshop |
| Velocity | 8 / 11 / 14 points per sprint | Use the median and range of the team's first three sprints, then re-run `python tools/generate.py` |
| Team | Product owner, BA, two developers, tester | Real team composition |
| Scope | Fixed at today's backlog | Add new stories to `stories.yaml`; the scope line rises |
| Sprint 0 | Not counted | Inception, environments, Definition of Done |

## What would change the plan

- **R1 grows if HSA's own pages must change first.** S-01 and S-27 touch HSA's site and link monitoring, which an outside team cannot schedule.
- **R2's S-26 (one rules table)** is the riskiest item: it changes how guidance pages are authored. A spike before R2 planning would firm up its 8 points.
- **S-25 (pre-fill SHARE)** is deliberately not planned: 13 points, unknown interfaces, and it needs SHARE's owners. It returns to the backlog after a discovery spike splits it.

## Definition of Done (proposed)

- Acceptance scenarios for the story pass in CI; manual UAT scenarios recorded.
- Keyboard and screen-reader checks done for any UI change (WCAG 2.1 AA).
- Rules changed only through the rules table, with the source page and as-at date cited.
- Product owner has accepted the story in the sprint review.
