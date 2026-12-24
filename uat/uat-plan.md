# User acceptance test plan: market-entry checker, Release 1

> **A plan, not a record.** No UAT has been run, and no product owner or user has signed anything. The roles below are assumed. The plan shows how acceptance of R1 would be organised and what evidence sign-off would rest on.

## 1. Purpose

Confirm, with people in the target roles, that R1 lets a regulatory executive find licences, registration route, fees, documents and SHARE access steps for a Class B device on one page, and that the answer is correct and safe to rely on. UAT is the product owner's acceptance of the release; it is not a substitute for the automated acceptance tests that run on every change.

## 2. Scope

| In scope (R1) | Out of scope |
|---|---|
| S-01, S-03, S-04, S-05, S-07, S-09, S-10, S-11, S-14, S-15, S-17, S-18, S-19, S-27 | R2 and R3 stories; SHARE itself; HSA's self-help tools; performance and security testing (separate plans) |

The full scenario list, with how each is verified, is in [acceptance-scenarios.md](acceptance-scenarios.md) (generated from `features/`).

## 3. Approach

1. **Automated acceptance scenarios** (`features/executable/`) must pass in CI on the UAT build before UAT starts. They are the regression baseline, not the UAT itself.
2. **Scenario walkthroughs.** UAT testers re-run the R1 scenarios by hand on the UAT build, reading the result as an applicant would, and record Pass / Fail / Blocked.
3. **Business-rule review.** A regulatory specialist checks the transcribed rules against HSA's current pages for the R1 personas (P1 and the IBR Condition 2 and EU+TGA examples) — scenario *A regulatory specialist confirms the document checklist matches the route guide*.
4. **Task-based sessions.** Five people matching persona P1 complete task 1 of the [usability test plan](https://github.com/LUOaini1213/hsa-eservice-ux-review/blob/main/testing/usability-test-plan.md) on the UAT build. Acceptance threshold: at least 4 of 5 name the licences, route and total fee correctly, and none chooses an immediate route the rules exclude.
5. **Accessibility.** Keyboard-only and NVDA + Chrome checks of the full P1 path (scenario *A screen reader announces each new question and the error*).

## 4. Entry criteria

- All R1 stories meet the Definition of Done ([release plan](../release/release-plan.md#definition-of-done-proposed)).
- CI green on the UAT build: backlog lint, BPMN validation, executable acceptance scenarios, mutation check.
- UAT environment reachable by testers; rules as-at date shown on the page.
- Testers briefed; test data (persona answers) issued.

## 5. Exit criteria

- 100% of R1 scenarios executed; every Automated and Manual R1 scenario passed or has an accepted workaround.
- No open Severity 1 or 2 defects; Severity 3 defects have an agreed fix release.
- Rule review completed with no unresolved discrepancy against HSA's current pages.
- Task-based threshold met (section 3, item 4).
- Sign-off form completed by the product owner ([signoff-template.md](signoff-template.md)).

## 6. Roles (assumed)

| Role | Responsibility |
|---|---|
| Product owner | Accepts or rejects the release; signs off |
| Business analyst (UAT lead) | Prepares scenarios and data, runs triage, reports progress |
| Regulatory specialist | Rule review; adjudicates "is this answer right?" |
| UAT testers (5, persona P1 profile) | Execute scenarios and tasks |
| Delivery team | Fixes defects; supports the environment |
| Accessibility tester | Keyboard and screen-reader checks |

## 7. Test data

Persona answer sets taken from the executable scenarios, so manual and automated runs use the same cases: P1 (Class B importer and wholesaler, FDA 510(k), marketed 3+ years, clean history), P2 (Class C, EU and TGA via MRA), IBR Condition 2 (Health Canada + FDA), ECR-2 (Class C, Health Canada + FDA; needs the Class C route from S-12, planned for R2), Class A importer, retail-only, re-export-only, retail plus re-export, "I don't know the class". No real company or device data is used.

## 8. Defect severity

| Severity | Meaning | Example | Release impact |
|---|---|---|---|
| 1 Critical | Wrong answer that could cost the applicant money or a registration | Immediate route recommended to an ineligible device; forfeiture warning missing | Blocks release |
| 2 Major | Required information missing or a path cannot be completed | Licence missing for an activity; keyboard user cannot finish | Blocks release unless workaround accepted |
| 3 Minor | Correct but unclear, inconsistent or cosmetic with user impact | Ambiguous label; source link to the wrong section | Fix in a later sprint |
| 4 Trivial | Cosmetic, no user impact | Spacing | Backlog |

Triage daily during UAT: BA, product owner, a developer; regulatory specialist for any rule question.

## 9. Schedule (indicative)

UAT would follow the last R1 sprint: one week of execution, two days for fixes and re-test, sign-off at the end of the second week. With the forecast in the release plan this falls after sprint 4 to 6.

## 10. Risks

| Risk | Mitigation |
|---|---|
| HSA pages change during UAT | Freeze the as-at date for UAT; re-run the rule review against live pages before sign-off |
| Testers who do not match P1 | Screen on role and experience before booking |
| Automated tests give false confidence | The mutation check plants chosen defects in a copy of the prototype and requires the executable scenarios to catch every one; it says nothing about defects nobody planted, which is why the rule review and walkthroughs remain |
