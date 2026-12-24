# Ordered product backlog

Generated from `backlog/stories.yaml` by `tools/generate.py`; do not edit by hand.

Order: release, then WSJF (cost of delay / job size), highest first, except that a story never comes before a same-release story it depends on. WSJF inputs use the modified Fibonacci scale 1-20 and are the author's assumptions for discussion in the inception workshop. INVEST columns are lint-checked against the data: *I* = no dependency inside the same release, *S* = 8 points or fewer, *T* = has acceptance scenarios.

| # | Story | Epic | Release | MoSCoW | Points | BV+TC+RR | WSJF | I | N | V | E | S | T | AC (exec/spec) | Built |
|---|---|---|---|---|---:|---|---:|---|---|---|---|---|---|---|---|
| 1 | **S-01** Reach the checker from every HSA entry point | E5 | R1 | Must | 2 | 13+13+8 | 17.00 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 0/2 | no |
| 2 | **S-17** Learn how to get access to SHARE | E2 | R1 | Must | 1 | 5+5+5 | 15.00 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 1/0 | yes |
| 3 | **S-04** Give my device's risk class or be sent to HSA's classification tools | E1 | R1 | Must | 3 | 8+8+8 | 8.00 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 1/0 | yes |
| 4 | **S-27** Get alerted to broken links on guidance pages | E5 | R1 | Must | 3 | 5+8+8 | 7.00 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 0/2 | no |
| 5 | **S-07** Be told what to fix when I miss an answer | E1 | R1 | Must | 2 | 5+3+5 | 6.50 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 2/0 | yes |
| 6 | **S-10** Complete the checker with the keyboard alone | E1 | R1 | Must | 3 | 5+5+8 | 6.00 | ✗ | ✓ | ✓ | ✓ | ✓ | ✓ | 1/1 | yes |
| 7 | **S-03** Get my dealer's licences from what my company will do | E1 | R1 | Must | 5 | 13+8+5 | 5.20 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 2/1 | yes |
| 8 | **S-05** Answer only the questions that matter to my case | E1 | R1 | Must | 5 | 8+5+3 | 3.20 | ✗ | ✓ | ✓ | ✓ | ✓ | ✓ | 1/0 | yes |
| 9 | **S-11** See the fastest Class B registration route I qualify for | E2 | R1 | Must | 8 | 20+8+13 | 5.12 | ✗ | ✓ | ✓ | ✓ | ✓ | ✓ | 3/0 | yes |
| 10 | **S-19** Be warned of forfeiture before choosing an immediate route | E3 | R1 | Must | 2 | 8+5+13 | 13.00 | ✗ | ✓ | ✓ | ✓ | ✓ | ✓ | 2/0 | yes |
| 11 | **S-18** Be told where HSA's own pages disagree | E3 | R1 | Must | 3 | 8+5+13 | 8.67 | ✗ | ✓ | ✓ | ✓ | ✓ | ✓ | 3/0 | yes |
| 12 | **S-14** See fees as application plus evaluation with a first-year total | E2 | R1 | Must | 3 | 8+5+3 | 5.33 | ✗ | ✓ | ✓ | ✓ | ✓ | ✓ | 1/1 | yes |
| 13 | **S-15** See the document checklist for my route | E2 | R1 | Must | 3 | 8+5+3 | 5.33 | ✗ | ✓ | ✓ | ✓ | ✓ | ✓ | 1/1 | yes |
| 14 | **S-09** Go back and change an answer | E1 | R1 | Must | 3 | 5+3+5 | 4.33 | ✗ | ✓ | ✓ | ✓ | ✓ | ✓ | 2/0 | yes |
| 15 | **S-02** See what the checker covers and its as-at date before I start | E3 | R2 | Should | 1 | 3+2+5 | 10.00 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 1/0 | yes |
| 16 | **S-08** Choose "None of these" without contradicting my other answers | E1 | R2 | Should | 1 | 3+1+3 | 7.00 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 1/0 | yes |
| 17 | **S-20** See the HSA source behind every result block | E3 | R2 | Should | 2 | 5+2+5 | 6.00 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 1/0 | yes |
| 18 | **S-06** See an honest progress count | E1 | R2 | Should | 1 | 2+1+2 | 5.00 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 2/0 | yes |
| 19 | **S-16** See which quality system evidence is accepted | E2 | R2 | Should | 2 | 5+2+3 | 5.00 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 1/0 | yes |
| 20 | **S-22** Print or save my answer as a PDF | E4 | R2 | Should | 1 | 3+1+1 | 5.00 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 1/0 | yes |
| 21 | **S-12** See my Class C route, including the EU-Australia MRA rule | E2 | R2 | Should | 5 | 8+3+8 | 3.80 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 2/0 | yes |
| 22 | **S-21** Retailers and re-exporters see what applies to them | E2 | R2 | Should | 3 | 5+2+3 | 3.33 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 3/0 | yes |
| 23 | **S-13** See my Class D route, including drug-device and excluded categories | E2 | R2 | Should | 5 | 8+2+5 | 3.00 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 3/0 | yes |
| 24 | **S-26** Maintain route conditions in one table | E5 | R2 | Should | 8 | 8+3+13 | 3.00 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 0/2 | no |
| 25 | **S-28** Test rule changes before they are published | E5 | R2 | Should | 5 | 5+2+8 | 3.00 | ✗ | ✓ | ✓ | ✓ | ✓ | ✓ | 0/1 | no |
| 26 | **S-23** Copy my answer as text for a colleague | E4 | R2 | Could | 2 | 3+1+1 | 2.50 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 1/0 | yes |
| 27 | **S-33** Answer the consent question with Yes or No, not both | E6 | R3 | Should | 1 | 3+2+5 | 10.00 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 0/1 | no |
| 28 | **S-32** Report as a clinic or home user without picking a hospital | E6 | R3 | Should | 1 | 3+2+3 | 8.00 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 0/1 | no |
| 29 | **S-29** File an initial mandatory report online and get a reference number | E6 | R3 | Should | 8 | 13+8+8 | 3.62 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 0/3 | no |
| 30 | **S-30** See which reporting deadline applies from the event category | E6 | R3 | Should | 3 | 8+8+8 | 8.00 | ✗ | ✓ | ✓ | ✓ | ✓ | ✓ | 0/1 | no |
| 31 | **S-34** Be sent to the right report form from the landing page | E6 | R3 | Should | 2 | 5+3+5 | 6.50 | ✗ | ✓ | ✓ | ✓ | ✓ | ✓ | 0/1 | no |
| 32 | **S-31** Look up IMDRF codes inside the form | E6 | R3 | Could | 5 | 5+2+3 | 2.00 | ✗ | ✓ | ✓ | ✓ | ✓ | ✓ | 0/1 | no |
| 33 | **S-24** Save my answers and continue later | E4 | R3 | Could | 5 | 3+1+2 | 1.20 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 0/2 | no |
| 34 | **S-25** Pre-fill my SHARE application from the answer | E4 | - | Won't | 13 | 13+2+3 | 1.38 | ✗ | ✓ | ✓ | ✓ | ✗ | ✓ | 0/1 | no |

## Story cards

### S-01 Reach the checker from every HSA entry point

**As** P1 (Regulatory executive at a distributor (Class B importer and wholesaler)), **I want** the "Check device's route" button and every self-help result link to open a working checker, **so that** I am not sent to google.com or a 404 page at the moment I need the answer.

- Epic E5 · R1 · Must · 2 points (relative to S-08: Content change on two pages plus redirects for two dead URLs; more places than S-08 but no logic.)
- WSJF 17.00: Most self-help results link to a 404 (A-02; 51 of 52 risk-class results on 15 October 2026), so the fix is valuable before anything else ships.
- Depends on: nothing · Review issues: A-01, A-02
- Acceptance: [The "Check device's route" button opens the checker](../features/spec/entry_and_upkeep.feature#L8); [Old checker addresses redirect instead of returning 404](../features/spec/entry_and_upkeep.feature#L15)
- INVEST notes: I: Redirects can point to the Registration overview until the checker is live.; N: Redirect target and wording of the 404 page are open to discussion.; V: Removes the two dead ends in the As-Is model.; E: Six known failing links from the link audit.; S: Fits well inside one sprint.; T: Link audit returns zero failures for the checker URLs.

### S-17 Learn how to get access to SHARE

**As** P1 (Regulatory executive at a distributor (Class B importer and wholesaler)), **I want** the Corppass steps for SHARE access in the result, **so that** my company's Corppass set-up does not block me after I have prepared everything.

- Epic E2 · R1 · Must · 1 points (relative to S-08: Static text block, same as S-08.)
- WSJF 15.00: Drop-off risk 4 in the task analysis; trivial to deliver.
- Depends on: nothing · Review issues: A-06
- Acceptance: [Class B importer and wholesaler with one FDA clearance (persona P1)](../features/executable/checker_result.feature#L15) (executable)
- INVEST notes: I: Static content.; N: Level of detail.; V: Removes a late blocker.; E: Two steps of text.; S: Hours.; T: Access section present on every result.

### S-04 Give my device's risk class or be sent to HSA's classification tools

**As** P1 (Regulatory executive at a distributor (Class B importer and wholesaler)), **I want** to pick the risk class, or say I don't know, **so that** I either get the route for my class or know to classify the device first.

- Epic E1 · R1 · Must · 3 points (relative to S-14: Same size as S-14: one question, one blocker message, two outbound links.)
- WSJF 8.00: Class drives every later rule, and an unsure user must not get a route.
- Depends on: nothing · Review issues: A-06
- Acceptance: [Not knowing the risk class blocks the route and points to HSA's tools](../features/executable/checker_questions.feature#L83) (executable)
- INVEST notes: I: No dependencies.; N: Whether to embed the classification tool is open.; V: Stops users choosing a route for an unknown class.; E: Five options, one branch.; S: A few days.; T: 'I don't know' shows the blocker and tool links.

### S-27 Get alerted to broken links on guidance pages

**As** CO (Content owner who maintains regulatory guidance pages (assumed role, not validated)), **I want** a scheduled link check that alerts me when a link fails, **so that** dead ends like the 404 checker are fixed within days.

- Epic E5 · R1 · Must · 3 points (relative to S-14: Same as S-14: crawler config, schedule and an alert channel.)
- WSJF 7.00: Stops the A-01 and A-02 class of defect from recurring.
- Depends on: nothing · Review issues: A-01, A-02
- Acceptance: [A broken link raises an alert within one day](../features/spec/entry_and_upkeep.feature#L26); [Redirects that end on a working page are not reported](../features/spec/entry_and_upkeep.feature#L34)
- INVEST notes: I: No dependencies.; N: Schedule and alert channel.; V: Prevents dead ends.; E: The review already scripts an audit of 560 links (552 checked over HTTP).; S: Days.; T: A planted broken link raises an alert.

### S-07 Be told what to fix when I miss an answer

**As** P1 (Regulatory executive at a distributor (Class B importer and wholesaler)), **I want** an error message next to the question when I continue without choosing, **so that** I can correct it without guessing.

- Epic E1 · R1 · Must · 2 points (relative to S-08: S-08 plus an announced error state and focus handling.)
- WSJF 6.50: Required for accessibility conformance; cheap.
- Depends on: nothing · Review issues: none
- Acceptance: [Continuing without an answer explains what to fix](../features/executable/checker_questions.feature#L41) (executable); [A single-choice question asks for one option](../features/executable/checker_questions.feature#L48) (executable)
- INVEST notes: I: Works on any question.; N: Message wording.; V: Prevents silent failure.; E: Known pattern.; S: A day or two.; T: Error text and role=alert.

### S-10 Complete the checker with the keyboard alone

**As** P1 (Regulatory executive at a distributor (Class B importer and wholesaler)), **I want** focus to move to each new question and every control to work with Tab, Space and Enter, **so that** I can use the checker without a mouse or with a screen reader.

- Epic E1 · R1 · Must · 3 points (relative to S-14: Like S-14 in size: focus management across two screen types plus manual screen-reader checks.)
- WSJF 6.00: Accessibility is a release criterion for a public service, and late fixes are expensive.
- Depends on: S-07 · Review issues: none
- Acceptance: [Completing the checker with the keyboard only](../features/executable/checker_questions.feature#L95) (executable); [A screen reader announces each new question and the error](../features/spec/manual_uat.feature#L8)
- INVEST notes: I: Error focus behaviour comes from S-07 in the same release.; N: Focus target (heading or first input) is open.; V: Keyboard and screen-reader users can finish.; E: Known pattern.; S: Within a sprint.; T: Keyboard-only run reaches the result; screen reader check in UAT.

### S-03 Get my dealer's licences from what my company will do

**As** P1 (Regulatory executive at a distributor (Class B importer and wholesaler)), **I want** to tick the activities my company will carry out with the device, **so that** I am told which dealer's licences I need without interpreting licence prose.

- Epic E1 · R1 · Must · 5 points (relative to S-14: Like S-14 it adds a result block, but also a multi-select question and five activity rules with exceptions (retail, re-export, own manufacture).)
- WSJF 5.20: Licences are needed by every supplying company; decision 5 in the task analysis.
- Depends on: nothing · Review issues: A-06
- Acceptance: [Class B importer and wholesaler with one FDA clearance (persona P1)](../features/executable/checker_result.feature#L15) (executable); [A manufacturer without a UEN needs one licence and ACRA registration first](../features/executable/checker_result.feature#L161) (executable); [Test participants understand the activity options](../features/spec/manual_uat.feature#L29)
- INVEST notes: I: Can ship with the result page showing licences only.; N: Activity labels in plain language are open to testing.; V: Answers 'which licences?' directly.; E: Rules listed in the Quick Guide and licence page.; S: One question, one result block.; T: Activity combinations map to licence lists.

### S-05 Answer only the questions that matter to my case

**As** P1 (Regulatory executive at a distributor (Class B importer and wholesaler)), **I want** questions about approvals, history and safety to appear only when they can change my answer, **so that** I finish quickly and am not asked things that do not apply.

- Epic E1 · R1 · Must · 5 points (relative to S-14: Bigger than S-14: show-conditions for six questions interact with class and approval count.)
- WSJF 3.20: Shortens the Class A and retail paths to three questions.
- Depends on: S-04 · Review issues: A-06
- Acceptance: [A Class A importer answers only three questions](../features/executable/checker_questions.feature#L15) (executable)
- INVEST notes: I: Needs the class answer from S-04 in the same release.; N: Which questions to always show is open.; V: Fewer questions for most users.; E: Show-conditions are enumerable.; S: Within a sprint.; T: Question count per path is checkable.

### S-11 See the fastest Class B registration route I qualify for

**As** P1 (Regulatory executive at a distributor (Class B importer and wholesaler)), **I want** the checker to work out the route from my approvals, marketing history, safety record and rejections, **so that** I do not have to interpret the route table against my device.

- Epic E2 · R1 · Must · 8 points (relative to S-11: Anchor story for 8 points.)
- WSJF 5.12: The route is the decision users find hardest and the one with a financial penalty when wrong.
- Depends on: S-04, S-05 · Review issues: A-03, A-06, A-16
- Acceptance: [Class B importer and wholesaler with one FDA clearance (persona P1)](../features/executable/checker_result.feature#L15) (executable); [For Class B, EU and TGA approvals count as one](../features/executable/checker_result.feature#L55) (executable); [One failed condition rules out every Class B immediate route](../features/executable/checker_result.feature#L75) (executable)
- INVEST notes: I: Needs class (S-04) and the conditional questions (S-05) in the same release.; N: Whether to show all open routes or only the fastest.; V: Answers decisions 1 and 2 in the task analysis.; E: Anchor.; S: Largest story that still fits one sprint.; T: Each condition combination maps to one route.

### S-19 Be warned of forfeiture before choosing an immediate route

**As** P1 (Regulatory executive at a distributor (Class B importer and wholesaler)), **I want** the consequence of an eligibility error shown next to an immediate route, **so that** I check every condition before I commit.

- Epic E3 · R1 · Must · 2 points (relative to S-08: S-08 plus class-specific wording (forfeit for B, non-refund for C).)
- WSJF 13.00: Highest risk reduction per point in the backlog.
- Depends on: S-11 · Review issues: A-04
- Acceptance: [P1's immediate route carries the forfeiture warning but no conflict warning](../features/executable/checker_trust.feature#L33) (executable); [No forfeiture warning when no immediate route is recommended](../features/executable/checker_trust.feature#L63) (executable)
- INVEST notes: I: Shown only for S-11's immediate routes, same release.; N: Placement.; V: Avoids lost registrations.; E: Two messages.; S: Hours.; T: Warning appears when an immediate route is recommended.

### S-18 Be told where HSA's own pages disagree

**As** P1 (Regulatory executive at a distributor (Class B importer and wholesaler)), **I want** a warning when a route's guide leaves out a condition that the overview lists, with the stricter reading applied, **so that** I do not rely on the more permissive page and apply for a route my device does not qualify for.

- Epic E3 · R1 · Must · 3 points (relative to S-14: Same as S-14: per-route flags and one warning block.)
- WSJF 8.67: Guards against relying on the more permissive page. The three conflicts affect ECR-1, ECR-2 and EDR (Classes C and D) only, their guides do not say what an eligibility error costs (A-03), and the warning scenario needs the Class C route that S-12 plans for R2, so its Must and R1 placement should be challenged in the workshop.
- Depends on: S-11 · Review issues: A-03
- Acceptance: [Conflicting HSA pages are flagged for the Class C expedited route ECR-2](../features/executable/checker_trust.feature#L16) (executable); [P1's immediate route carries the forfeiture warning but no conflict warning](../features/executable/checker_trust.feature#L33) (executable); [IBR Condition 2 carries no conflict warning, as its guide states the past-rejection condition](../features/executable/checker_trust.feature#L48) (executable)
- INVEST notes: I: Attaches to S-11's routes, same release.; N: Wording; whether to name the pages.; V: Prevents a wrong route choice.; E: Three known conflicts (ECR-1, ECR-2, EDR).; S: Days.; T: Warning appears for ECR-2 (Class C) and not for IBR Condition 2 (Class B).

### S-14 See fees as application plus evaluation with a first-year total

**As** P1 (Regulatory executive at a distributor (Class B importer and wholesaler)), **I want** the route's application and evaluation fees and an indicative total including licences, **so that** I can budget without adding figures from three tables.

- Epic E2 · R1 · Must · 3 points (relative to S-14: Anchor story for 3 points.)
- WSJF 5.33: Removes arithmetic the applicant does today (A-08; decisions 4 and 8 in the task analysis).
- Depends on: S-03, S-11 · Review issues: A-08
- Acceptance: [Class B importer and wholesaler with one FDA clearance (persona P1)](../features/executable/checker_result.feature#L15) (executable); [A finance colleague can reproduce the total from HSA's fees page](../features/spec/manual_uat.feature#L23)
- INVEST notes: I: Totals licence fees (S-03) and route fees (S-11), both in R1.; N: Whether to include retention fees.; V: Budget in one figure.; E: Anchor.; S: Days.; T: Total for P1 is a fixed figure.

### S-15 See the document checklist for my route

**As** P1 (Regulatory executive at a distributor (Class B importer and wholesaler)), **I want** a checklist of the documents my recommended route needs, **so that** I can start preparing without opening a generic guidance index.

- Epic E2 · R1 · Must · 3 points (relative to S-14: Same as S-14: one block, lists already transcribed.)
- WSJF 5.33: Documents are the longest lead-time item for applicants.
- Depends on: S-11 · Review issues: A-09
- Acceptance: [Class B importer and wholesaler with one FDA clearance (persona P1)](../features/executable/checker_result.feature#L15) (executable); [A regulatory specialist confirms the document checklist matches the route guide](../features/spec/manual_uat.feature#L16)
- INVEST notes: I: Needs the recommended route from S-11, same release.; N: Linking each document to its template.; V: Answers decision 3.; E: Lists exist per route.; S: Days.; T: Item count per route.

### S-09 Go back and change an answer

**As** P1 (Regulatory executive at a distributor (Class B importer and wholesaler)), **I want** a Back button that keeps my earlier answers selected, **so that** I can correct one answer without starting again.

- Epic E1 · R1 · Must · 3 points (relative to S-14: Same as S-14: state handling plus discarding answers to questions no longer shown.)
- WSJF 4.33: A stale answer driving the route would be a wrong answer, not just an annoyance.
- Depends on: S-05 · Review issues: A-03
- Acceptance: [Going back keeps my earlier answer](../features/executable/checker_questions.feature#L73) (executable); [Changing answers from the result starts again at the first question](../features/executable/checker_trust.feature#L105) (executable)
- INVEST notes: I: Discarding hidden answers depends on S-05's show-conditions, same release.; N: A summary page with edit links is an alternative.; V: Corrections without restarting.; E: Known state model.; S: Within a sprint.; T: Previous selection is still checked after Back.

### S-02 See what the checker covers and its as-at date before I start

**As** P1 (Regulatory executive at a distributor (Class B importer and wholesaler)), **I want** a notice saying the tool is independent, what it does not cover and the date its rules were read, **so that** I know how far to rely on the answer.

- Epic E3 · R2 · Should · 1 points (relative to S-08: Static content plus one injected date, same size as S-08.)
- WSJF 10.00: Cheap and lowers the risk of the answer being read as regulatory advice.
- Depends on: nothing · Review issues: A-18
- Acceptance: [The tool says what it is and when its rules were read](../features/executable/checker_trust.feature#L11) (executable)
- INVEST notes: I: No dependencies.; N: Exact wording to agree with the content owner.; V: Sets expectations and avoids over-reliance.; E: Text block of known length.; S: Under a day.; T: Notice and date visible on load.

### S-08 Choose "None of these" without contradicting my other answers

**As** P2 (Regulatory executive importing a Class C device with MRA-based EU and TGA approvals), **I want** the "None of these" option to clear the agencies I ticked, and an agency to clear "None of these", **so that** my answer cannot say both.

- Epic E1 · R2 · Should · 1 points (relative to S-08: Anchor story for 1 point.)
- WSJF 7.00: Same defect pattern as the users' e-form consent question (B-07).
- Depends on: nothing · Review issues: B-07
- Acceptance: ["None of these" and an agency cannot both be ticked](../features/executable/checker_questions.feature#L56) (executable)
- INVEST notes: I: No dependencies.; N: Could be a separate yes/no question instead.; V: Removes contradictory input.; E: Anchor.; S: Hours.; T: Checkbox states after each click.

### S-20 See the HSA source behind every result block

**As** P1 (Regulatory executive at a distributor (Class B importer and wholesaler)), **I want** each block to link to the HSA page it was transcribed from, opening in a new tab, **so that** I can check the rule myself.

- Epic E3 · R2 · Should · 2 points (relative to S-08: S-08 plus a source registry.)
- WSJF 6.00: Builds trust; cheap once sources are catalogued.
- Depends on: S-11 · Review issues: A-03
- Acceptance: [Every source link opens the HSA page in a new tab](../features/executable/checker_trust.feature#L74) (executable)
- INVEST notes: I: S-11 ships in R1.; N: Inline or footnote style.; V: Users can verify.; E: Known source list.; S: Days.; T: Links present and open in a new tab.

### S-06 See an honest progress count

**As** P1 (Regulatory executive at a distributor (Class B importer and wholesaler)), **I want** the counter to say "of up to N" when later questions depend on my answers, **so that** I am not told there are more questions than I will see.

- Epic E1 · R2 · Should · 1 points (relative to S-08: One display rule on existing state, same as S-08.)
- WSJF 5.00: Small trust gain, very cheap.
- Depends on: S-05 · Review issues: A-11
- Acceptance: [The progress counter never overstates the number of questions](../features/executable/checker_questions.feature#L25) (executable); [The first question shows an upper bound, not a fixed total](../features/executable/checker_questions.feature#L37) (executable)
- INVEST notes: I: S-05 ships in R1, before this story.; N: A step indicator without a total is an alternative.; V: Avoids the overstated 'of 15' pattern.; E: One function.; S: Hours.; T: Counter text on the first question.

### S-16 See which quality system evidence is accepted

**As** P1 (Regulatory executive at a distributor (Class B importer and wholesaler)), **I want** the QMS evidence for each licence as a "one of these" list, **so that** I know a single certificate is enough.

- Epic E2 · R2 · Should · 2 points (relative to S-08: S-08 plus class-dependent variants for Class A and re-export.)
- WSJF 5.00: Answers decisions 6 and 7; secondary to the route.
- Depends on: S-03 · Review issues: A-06
- Acceptance: [Quality system evidence is a choice of one, with a Class A declaration](../features/executable/checker_result.feature#L209) (executable)
- INVEST notes: I: S-03 ships in R1.; N: Order of options.; V: Prevents over-preparing.; E: Short lists.; S: Days.; T: List shown under each licence.

### S-22 Print or save my answer as a PDF

**As** P1 (Regulatory executive at a distributor (Class B importer and wholesaler)), **I want** a print button on the result, **so that** I can file the answer with the application work.

- Epic E4 · R2 · Should · 1 points (relative to S-08: Browser print plus a print stylesheet.)
- WSJF 5.00: Low effort, moderate value.
- Depends on: S-11 · Review issues: none
- Acceptance: [The answer can be printed or saved as PDF](../features/executable/checker_trust.feature#L84) (executable)
- INVEST notes: I: S-11 ships in R1.; N: PDF generation server-side is an option.; V: Record for the team.; E: Known.; S: Hours.; T: Print dialog is requested.

### S-12 See my Class C route, including the EU-Australia MRA rule

**As** P2 (Regulatory executive importing a Class C device with MRA-based EU and TGA approvals), **I want** to be asked whether my EU and TGA approvals came via the MRA only when that matters, **so that** my approvals are counted the way the Class C guide says.

- Epic E2 · R2 · Should · 5 points (relative to S-11: Reuses S-11's structure; fewer new conditions but one new question.)
- WSJF 3.80: Same failure mode as S-11 (a route the device does not qualify for) for a smaller group.
- Depends on: S-11 · Review issues: A-03
- Acceptance: [Class C approvals granted via the EU-Australia MRA (persona P2)](../features/executable/checker_result.feature#L38) (executable); [A failed condition closes the faster Class C routes it applies to](../features/executable/checker_result.feature#L97) (executable)
- INVEST notes: I: S-11 ships in R1.; N: MRA wording.; V: Prevents miscounting approvals.; E: Mirrors S-11.; S: Within a sprint.; T: MRA question appears only for EU plus TGA.

### S-21 Retailers and re-exporters see what applies to them

**As** P1 (Regulatory executive at a distributor (Class B importer and wholesaler)), **I want** companies that only sell to end users, only re-export, or do only these two things to get their own short answer, **so that** they are not shown a registration route they do not need.

- Epic E2 · R2 · Should · 3 points (relative to S-14: Same as S-14: two result variants and a text that combines them.)
- WSJF 3.33: Smaller groups; avoids misleading them.
- Depends on: S-03 · Review issues: A-06
- Acceptance: [A retailer needs no dealer's licence and no registration](../features/executable/checker_result.feature#L173) (executable); [Import solely for re-export uses the Special Access Route](../features/executable/checker_result.feature#L185) (executable); [A company that sells to end users and also re-exports gets both answers](../features/executable/checker_result.feature#L196) (executable)
- INVEST notes: I: S-03 ships in R1.; N: Depth of re-export guidance.; V: Correct short answer.; E: Two variants and their combination.; S: Days.; T: Retail path shows no licence.

### S-13 See my Class D route, including drug-device and excluded categories

**As** P1 (Regulatory executive at a distributor (Class B importer and wholesaler)), **I want** Class D special categories to change the route and fees, **so that** I get the right route for high-risk devices.

- Epic E2 · R2 · Should · 5 points (relative to S-11: Smaller than S-11: three route variants, separate drug-device fee table.)
- WSJF 3.00: Fewer applicants than Class B, high fees at stake.
- Depends on: S-11 · Review issues: A-03
- Acceptance: [Class D device with no reference approvals goes to the full route](../features/executable/checker_result.feature#L117) (executable); [An excluded category or a past rejection rules out the Class D expedited route](../features/executable/checker_result.feature#L130) (executable); [A Class D device containing a drug uses the drug-device fees](../features/executable/checker_result.feature#L149) (executable)
- INVEST notes: I: S-11 ships in R1.; N: Category grouping.; V: Covers the highest-fee class.; E: Mirrors S-11.; S: Within a sprint.; T: Full route and fee for a Class D device without approvals.

### S-26 Maintain route conditions in one table

**As** CO (Content owner who maintains regulatory guidance pages (assumed role, not validated)), **I want** route conditions held once and rendered into the overview, the guides and the checker, **so that** the pages cannot disagree again.

- Epic E5 · R2 · Should · 8 points (relative to S-11: Same as S-11: content model plus rendering into existing pages.)
- WSJF 3.00: Removes the root cause of A-03.
- Depends on: S-18 · Review issues: A-03
- Acceptance: [One edit to a route condition updates every page that shows it](../features/spec/entry_and_upkeep.feature#L40); [A page cannot publish a condition that is not in the table](../features/spec/entry_and_upkeep.feature#L46)
- INVEST notes: I: S-18 ships in R1.; N: Where the table lives.; V: No more conflicting pages.; E: Known content set.; S: Fits a sprint if rendering is limited to three pages.; T: Rendered conditions identical across pages.

### S-28 Test rule changes before they are published

**As** CO (Content owner who maintains regulatory guidance pages (assumed role, not validated)), **I want** a rule change to run the checker's acceptance tests before it goes live, **so that** an edit cannot silently change someone's route.

- Epic E5 · R2 · Should · 5 points (relative to S-14: Bigger than S-14: pipeline wiring and reviewer workflow.)
- WSJF 3.00: Protects S-26's single table.
- Depends on: S-26 · Review issues: A-03
- Acceptance: [A rule change that alters a persona's route is held for review](../features/spec/entry_and_upkeep.feature#L52)
- INVEST notes: I: Needs S-26's table, same release.; N: Review workflow.; V: Safe edits.; E: Known pattern.; S: Within a sprint.; T: A breaking edit is blocked.

### S-23 Copy my answer as text for a colleague

**As** P1 (Regulatory executive at a distributor (Class B importer and wholesaler)), **I want** to copy the whole answer as plain text, **so that** I can paste it into an email or ticket.

- Epic E4 · R2 · Could · 2 points (relative to S-08: S-08 plus a plain-text renderer that must stay in step with the page.)
- WSJF 2.50: Nice to have.
- Depends on: S-11 · Review issues: none
- Acceptance: [The answer can be copied as text for a colleague](../features/executable/checker_trust.feature#L94) (executable)
- INVEST notes: I: S-11 ships in R1.; N: Markdown or plain text.; V: Sharing.; E: Known.; S: Days.; T: Clipboard text contains the route.

### S-33 Answer the consent question with Yes or No, not both

**As** P4 (Nurse at a GP clinic reporting a device problem), **I want** the consent question to accept a single answer, **so that** my consent is unambiguous.

- Epic E6 · R3 · Should · 1 points (relative to S-08: Field type change, same as S-08.)
- WSJF 10.00: Ambiguous consent is a data-protection risk.
- Depends on: nothing · Review issues: B-07
- Acceptance: [Consent accepts only one answer](../features/spec/adverse_event.feature#L61)
- INVEST notes: I: Separate form.; N: Radio vs. single checkbox.; V: Clear consent.; E: One field.; S: Hours.; T: Selecting No clears Yes.

### S-32 Report as a clinic or home user without picking a hospital

**As** P4 (Nurse at a GP clinic reporting a device problem), **I want** the institution field to accept a clinic or "not applicable", **so that** I can submit a report that fits my setting.

- Epic E6 · R3 · Should · 1 points (relative to S-08: One field option, same as S-08.)
- WSJF 8.00: Removes a blocker for a whole user group at almost no cost.
- Depends on: nothing · Review issues: B-06
- Acceptance: [A clinic nurse reports without choosing a hospital](../features/spec/adverse_event.feature#L54)
- INVEST notes: I: Separate form.; N: Free text vs. option.; V: Clinics can report.; E: One field.; S: Hours.; T: Submit with 'Clinic' selected.

### S-29 File an initial mandatory report online and get a reference number

**As** P3 (Regulatory executive at a licensed importer filing a mandatory adverse event report), **I want** an online form instead of emailing a Word file, **so that** I get an acknowledgement and a reference number at submission.

- Epic E6 · R3 · Should · 8 points (relative to S-11: Like S-11 in size: 49 labelled fields and attachments, though rules are simpler.)
- WSJF 3.62: Statutory deadlines, and the pages reviewed mention no immediate acknowledgement (B-01).
- Depends on: nothing · Review issues: B-01
- Acceptance: [Submitting an initial report returns a reference number on screen](../features/spec/adverse_event.feature#L14); [Attachments are not limited by an email size cap](../features/spec/adverse_event.feature#L22); [A missing required field is named before submission](../features/spec/adverse_event.feature#L28)
- INVEST notes: I: No dependencies.; N: Form platform.; V: Tracked submission.; E: Field list known from the Word form.; S: Fits a sprint if attachments reuse the platform's upload.; T: Reference shown on submission.

### S-30 See which reporting deadline applies from the event category

**As** P3 (Regulatory executive at a licensed importer filing a mandatory adverse event report), **I want** the deadline (48 hours, 10 or 30 days) shown when I choose the event category, **so that** I file on time.

- Epic E6 · R3 · Should · 3 points (relative to S-14: Same as S-14: one mapping and one message.)
- WSJF 8.00: Late reports are a compliance failure.
- Depends on: S-29 · Review issues: B-04
- Acceptance: [The deadline follows from the event category](../features/spec/adverse_event.feature#L35)
- INVEST notes: I: Lives in S-29's form, same release.; N: Show date or countdown.; V: On-time filing.; E: Three categories.; S: Days.; T: Category maps to deadline.

### S-34 Be sent to the right report form from the landing page

**As** P3 (Regulatory executive at a licensed importer filing a mandatory adverse event report), **I want** the landing page to ask whether I am a dealer or a user before showing a form, **so that** dealers do not file mandatory reports on the users' form.

- Epic E6 · R3 · Should · 2 points (relative to S-08: S-08 plus one routing question.)
- WSJF 6.50: Prevents mandatory reports going to the wrong channel.
- Depends on: S-29 · Review issues: B-08
- Acceptance: [The landing page sends each reporter to the right form](../features/spec/adverse_event.feature#L68)
- INVEST notes: I: Routes to S-29's form, same release.; N: Wording of the question.; V: Right channel.; E: One page.; S: Days.; T: Dealer choice opens the dealer form.

### S-31 Look up IMDRF codes inside the form

**As** P3 (Regulatory executive at a licensed importer filing a mandatory adverse event report), **I want** to search IMDRF terms from the form, **so that** I do not switch to another website mid-report.

- Epic E6 · R3 · Could · 5 points (relative to S-14: Bigger than S-14: code list import, search and licence check of the code list.)
- WSJF 2.00: Saves time but reports can be filed without it.
- Depends on: S-29 · Review issues: B-03
- Acceptance: [Finding an IMDRF code without leaving the form](../features/spec/adverse_event.feature#L47)
- INVEST notes: I: Lives in S-29's form, same release.; N: Search vs. picker.; V: Fewer context switches.; E: Known code list.; S: Within a sprint.; T: Term search returns its code.

### S-24 Save my answers and continue later

**As** P1 (Regulatory executive at a distributor (Class B importer and wholesaler)), **I want** a link that restores my answers, **so that** I can check a fact with a colleague and come back.

- Epic E4 · R3 · Could · 5 points (relative to S-14: Bigger than S-14: state encoding, versioning when rules change, privacy review.)
- WSJF 1.20: The checker is short (9 questions at most), so few sessions should need saving; an assumption.
- Depends on: S-05 · Review issues: none
- Acceptance: [A saved link restores my answers](../features/spec/take_away.feature#L6); [A saved link made under older rules says so](../features/spec/take_away.feature#L14)
- INVEST notes: I: S-05 ships in R1.; N: Link vs. account-based save.; V: Interrupted sessions.; E: Known pattern; privacy review adds uncertainty.; S: Within a sprint.; T: Link restores the same result.

### S-25 Pre-fill my SHARE application from the answer

**As** P1 (Regulatory executive at a distributor (Class B importer and wholesaler)), **I want** the result to start my SHARE licence and registration applications with the facts I gave, **so that** I do not re-enter them.

- Epic E4 · not planned · Won't · 13 points (relative to S-11: Larger than S-11: integration with a system behind Corppass that this project cannot see. Too big and too uncertain; must be split after discovery.)
- WSJF 1.38: Valuable but needs SHARE's owners; out of scope for this backlog.
- Depends on: S-15, S-17 · Review issues: A-06
- Acceptance: [Starting a SHARE application from the result](../features/spec/take_away.feature#L21)
- INVEST notes: I: Depends on SHARE interfaces that are unknown.; N: Deep link with parameters vs. API.; V: Removes re-keying.; E: Estimated with high uncertainty only.; S: 13 points; split after a discovery spike.; T: Fields in SHARE match the answers.
