# Inception workshop plan

> **A plan, not a record.** No workshop has taken place. This is the agenda a business analyst would propose to start delivery of the checker, with the artefacts in this repository as pre-reads and strawmen to be challenged, not answers to be approved.

**Format:** two half-days, in person or remote with a shared whiteboard. **Participants (assumed roles):** product owner, regulatory policy lead, guidance content owner, two developers, tester, UX designer, business analyst (facilitator). Optional for session 6: SHARE system owner.

**Pre-reads (sent three working days before):** the review's [issue log](https://github.com/LUOaini1213/hsa-eservice-ux-review/blob/main/review/02-issue-log.md), the [As-Is BPMN](../process/rendered/as-is.png), the [prototype](https://luoaini1213.github.io/hsa-eservice-ux-review/), this repository's [vision](01-product-vision.md).

## Day 1: why and what

| Time | Session | Activity | Output |
|---|---|---|---|
| 0:00–0:20 | 1. Kick-off | Goals of the two days, working agreements, parking lot | Shared expectations |
| 0:20–1:00 | 2. Why are we here? | Elevator pitch and vision board: participants edit the strawman; "not-list" | Agreed pitch and not-list |
| 1:00–1:45 | 3. Who is it for? | Validate personas P1–P4 against helpdesk knowledge; value proposition canvas per persona | Personas marked *confirmed / assumption / wrong* |
| 1:45–2:00 | Break | | |
| 2:00–3:00 | 4. How does it work today? | Walk the As-Is BPMN; mark pain points and the 9 decisions; policy lead corrects any rule read wrongly | Annotated As-Is; rule corrections logged |
| 3:00–3:40 | 5. What could it be? | Walk the To-Be BPMN and prototype; "what would make this unsafe to release?" | Risks list; To-Be changes |

## Day 2: how much and in what order

| Time | Session | Activity | Output |
|---|---|---|---|
| 0:00–1:00 | 6. Story mapping | Rebuild the story map with sticky notes from the strawman; add missing steps; draw release lines | Story map v1 and release slices |
| 1:00–1:40 | 7. Splitting and acceptance | Take the epic X-01 and compare three splits; write acceptance examples for S-11 together (example mapping: rules, examples, questions) | Chosen split; S-11 examples |
| 1:40–1:55 | Break | | |
| 1:55–2:40 | 8. Prioritise and size | WSJF scoring of R1 candidates by the product owner and policy lead; relative estimation (planning poker) against three anchor stories | Scored, sized R1 backlog |
| 2:40–3:10 | 9. Risks and Definition of Done | Pre-mortem: "it is six months later and the checker was withdrawn — why?"; agree DoD | Risk register; DoD |
| 3:10–3:40 | 10. Plan and next steps | Forecast R1 from the team's estimate of capacity; agree Sprint 1 goal and UAT approach | Release forecast range; Sprint 1 goal |

## Facilitation notes

- Start every rule discussion from the HSA page it came from; the policy lead's reading wins over the transcription.
- Estimates come from the delivery team, not the BA. The strawman points in `backlog/stories.yaml` are thrown away at session 8 and replaced.
- Keep a visible "assumptions" column; anything in it becomes a spike or a test task, not a story.
- Re-run `python tools/generate.py` after the workshop so the story map, backlog, Jira CSV and forecast reflect what was agreed.

## Questions to resolve in the workshop

1. Is the checker HSA's own service, or guidance for a third party to host? (Affects branding, S-01, S-25.)
2. Who owns the rules table (S-26) and how quickly must a rule change reach the checker?
3. Is "stricter reading" acceptable as the policy where pages disagree, or must pages be fixed first?
4. Should R3 (adverse event reporting) be a separate product with its own owner?
