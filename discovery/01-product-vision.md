# Product vision

> Planning artefact written by one person from public information. It has not been agreed with HSA or anyone else; in a real engagement it would be a draft to test in the inception workshop ([04](04-inception-workshop-plan.md)).

## Elevator pitch

**For** regulatory staff at companies bringing a medical device to the Singapore market,
**who** today need 13 pages, 19 page loads and 9 rule interpretations to learn what licences, registration route, fees and documents apply to them,
**the** market-entry checker **is a** guided pre-application questionnaire
**that** turns up to nine factual questions into one cited answer: licences, the fastest eligible route, fees with a first-year total, the document checklist and the SHARE access steps.
**Unlike** the current route table and guides, whose conditions differ between pages, and the requirements checker that HSA's own tools link to but which returns HTTP 404,
**our product** applies the stricter reading wherever pages disagree, warns when a route's guide leaves out a condition that the overview lists, and warns before the one choice that forfeits fees.

The 13 / 19 / 9 figures are task-model estimates for persona P1 from the review ([task analysis](https://github.com/LUOaini1213/hsa-eservice-ux-review/blob/main/review/03-task-analysis.md)), not observations of real users.

## Vision board

| | |
|---|---|
| **Target group** | Regulatory executives at distributors, importers and manufacturers (P1, P2). Secondary: dealers and clinics reporting adverse events (P3, P4). Internal: content owners of the guidance pages (assumed role). |
| **Needs** | Know what applies before preparing anything; avoid the forfeiture of an ineligible immediate route; budget fees; get SHARE access in time. |
| **Product** | A one-page checker with transcribed rules and cited sources; later, one maintained rules table and an online adverse-event form. |
| **Business goals (hypothesised)** | Fewer "what do I need?" enquiries; fewer rejected or withdrawn immediate-route applications; no dead links on entry points; reports filed on time with an acknowledgement. |
| **Measures** | See *Outcome measures* below. All are proposals: a baseline would have to come from HSA's own enquiry and application data, which this project does not have. |

## Outcome measures (proposed)

| Outcome | Leading indicator | How it would be measured |
|---|---|---|
| Applicants know what applies | 4 of 5 usability-test participants name licences, route and total fee correctly | Moderated test, [test plan](https://github.com/LUOaini1213/hsa-eservice-ux-review/blob/main/testing/usability-test-plan.md) |
| Less effort | P1's interpretive decisions 9 → 0; page loads 19 → 2 | Task model now; time-on-task in the test later |
| Fewer costly mistakes | No participant picks an excluded immediate route | Test task 3; in production, share of immediate-route applications withdrawn |
| Entry points work | 0 broken links to the checker in the daily link audit | S-27 |
| Timely adverse-event reports | Every submission shows a reference number | S-29 |

## Scope

**In:** the market-entry checker (Journey A in the review), rules upkeep, and the dealer and user adverse-event forms (Journey B).
**Out:** SHARE itself (behind Corppass, not visible to this project), the self-help classification tools (linked, not replaced), Priority Review Scheme eligibility, change notifications, clinical trials, regulatory advice.

## Not-list

The checker does not decide a device's risk class, does not submit anything to HSA, and does not reduce the documents HSA requires — it only reduces the effort of finding out what they are.
