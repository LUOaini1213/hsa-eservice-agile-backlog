# HSA e-service agile backlog

An agile business-analysis package for one proposed product: a **medical-device market-entry checker** that tells a company, on one page, which dealer's licences, registration route, fees, documents and access steps apply to its device. It takes the redesign from my earlier [independent UX review of HSA's medical-device e-services](https://github.com/LUOaini1213/hsa-eservice-ux-review) and turns it into what a delivery team would need: vision, process models, a story map, a prioritised and estimated backlog, executable acceptance criteria, a release forecast and a UAT plan.

**Rendered view:** <https://luoaini1213.github.io/hsa-eservice-agile-backlog/> · **Live prototype:** <https://luoaini1213.github.io/hsa-eservice-ux-review/> (the tests run on the pinned copy in [`prototype/`](prototype/SOURCE.md))

> Independent portfolio work by Wenjie Luo, built from public pages only. It is not commissioned by, affiliated with or endorsed by the Health Sciences Authority (HSA). No workshop, sprint, stakeholder interview or user test has taken place: stakeholders are assumed roles, estimates and priorities are my own assumptions written to be challenged, and the release dates are a forecast from an assumed velocity, not actuals.

## The backlog in numbers

- **34 user stories** in **6 epics**, from five personas (four from the review, one assumed internal role).
- **107 story points** planned across **3 releases**; one 13-point story is deliberately left unplanned until a discovery spike splits it.
- MoSCoW: **14 Must**, **16 Should**, **3 Could**, **1 Won't**. Every Must sits in R1; the lint fails otherwise.
- **51 Gherkin scenarios**; **29** of them are executable and expand to **38 automated runs** against the prototype. The other **22** specify stories the prototype does not build, or checks that need a person.
- **22 of 34** stories are already built in the prototype; for each one the lint requires at least one executable scenario, and for every unbuilt story it forbids one.
- Forecast at an assumed 8–14 points per two-week sprint: R1 in **4 to 6 sprints**, all three releases in **8 to 14 sprints**. This is a planning forecast, not a commitment, and it lets points run over sprint boundaries; finishing whole stories inside each sprint can take longer.

## Walk-through (10 minutes)

| # | Look at | What it shows |
|---|---|---|
| 1 | [Product vision](discovery/01-product-vision.md) | Elevator pitch, vision board, proposed outcome measures, scope and not-list |
| 2 | [Value proposition canvas](discovery/02-value-proposition-canvas.md) | Jobs, pains and gains for persona P1, each pain tied to a review finding |
| 3 | [Stakeholder map](discovery/03-stakeholder-map.md) | Power/interest grid and RACI for assumed roles |
| 4 | [Inception workshop plan](discovery/04-inception-workshop-plan.md) | Two half-day agenda: vision, personas, As-Is/To-Be walk, story mapping, example mapping, WSJF, planning poker, pre-mortem |
| 5 | [As-Is](process/rendered/as-is.png) and [To-Be](process/rendered/to-be.png) BPMN | Pools, lanes, gateways and message flows; [`.bpmn` sources](process/) open in bpmn.io or Camunda Modeler |
| 6 | [UML sequence](uml/rendered/checker-sequence.png) and [activity](uml/rendered/checker-activity.png) diagrams | The checker's question loop and result assembly, from the prototype's code |
| 7 | [User story map](backlog/story-map.md) | Backbone of 7 user activities, sliced into 3 releases |
| 8 | [Ordered backlog](backlog/backlog.md) and [stories.yaml](backlog/stories.yaml) | Stories with INVEST checks, MoSCoW, WSJF inputs, relative estimates with rationale, dependencies |
| 9 | [Vertical slicing](backlog/stories.yaml) (`splitting:` at the end) | One epic split three ways — by workflow step, by business rule, by happy path — and why one was chosen |
| 10 | [Acceptance criteria](features/) | Gherkin; `executable/` runs against the prototype, `spec/` specifies unbuilt and manual checks |
| 11 | [Release plan and forecast](release/release-plan.md) | Burn-up from estimates and an assumed velocity range |
| 12 | [UAT plan](uat/uat-plan.md), [scenarios](uat/acceptance-scenarios.md), [sign-off template](uat/signoff-template.md) | Entry/exit criteria, severity, roles, sign-off |
| 13 | [Jira CSV](backlog/jira-import.csv) | Epics and stories with parent links, points, priority and fix version for Jira's CSV importer |

## How the pieces check each other

Everything is plain text in the repository and checked in CI:

| Check | What fails it |
|---|---|
| `tools/lint_backlog.py` | JSON Schema violations; a WSJF score that does not follow from its inputs; an estimate off the Fibonacci scale or not relative to an anchor story; an INVEST claim the data contradicts (e.g. *Small* ticked on a 13-pointer, *Independent* ticked with a same-release dependency); a dependency cycle or a dependency on a later release; a Must outside R1; a review issue ID that does not exist; a story without acceptance scenarios; a horizontal slice; a Gherkin syntax error |
| `tools/validate_bpmn.py` | The OMG BPMN 2.0 XSD (vendored, hash-checked), plus a model lint: unreachable or dead-end nodes, unlabelled gateway branches, elements missing from the diagram, nodes in two lanes, message flows inside one pool |
| `tools/render_diagrams.py --check` | bpmn-js import warnings, Mermaid parse errors, or a rendered SVG that no longer matches its model |
| `pytest` (pytest-bdd + Playwright) | Any executable acceptance scenario failing against the pinned copy of the prototype in `prototype/` |
| `tools/check_harness.py` | A Then step with no assertion, or a feature file not bound to the tests |
| `tools/generate.py --check` | A stale story map, backlog table, Jira CSV, forecast, release plan, UAT list or site |
| `tools/build_bpmn.py --check` | A `.bpmn` file that differs from its generator |
| `tools/check_readme.py` | Any bold number in this README, or the assumed velocity, that differs from `metrics.json` |
| `tools/mutate.py` | Plants **72 defects** — in the backlog, the Gherkin, the BPMN and UML, the prototype under test, the test harness, the forecast and this README — and fails unless the matching check reports every one (a crash or timeout does not count) |

The mutation check matters because "all green" proves nothing on its own: each planted defect is a realistic mistake (a fee transcribed wrong, a 13-point story ticked as Small, a gateway branch without a label, a Then step whose assertion was deleted) and CI only passes if the relevant check goes red for it. The defects were chosen by the author of the checks, so this shows that these mistakes are caught, not what share of unknown ones would be.

## Run it

Python 3.11 and Node 20 or later.

```sh
python -m venv .venv && . .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python -m playwright install chromium
npm ci

python tools/lint_backlog.py                         # backlog + Gherkin
python tools/validate_bpmn.py                        # BPMN XSD + lint
python tools/build_bpmn.py --check                   # .bpmn files match the generator
python tools/render_diagrams.py --check              # bpmn-js and Mermaid
python -m pytest                                     # executable acceptance criteria
python tools/check_harness.py
python tools/generate.py --check                     # derived files up to date
python tools/check_readme.py
python tools/mutate.py                               # about 15 minutes
```

To change the backlog, edit `backlog/stories.yaml` or a feature file, then run `python tools/generate.py`; to change a process, edit the model in `tools/build_bpmn.py`, then run `python tools/build_bpmn.py`, `python tools/render_diagrams.py` and `python tools/generate.py`.

## Limits worth knowing

- **One author, no team.** Priorities, WSJF scores and story points are mine; in a real engagement the product owner scores value and the team estimates. The inception plan says where each would be replaced.
- **The prototype is a concept.** Its rules were transcribed from HSA's public pages as read on 15 October 2026. The executable scenarios prove the prototype behaves as the acceptance criteria say, not that the rules are legally correct — that is the regulatory specialist's job in UAT.
- **One prototype warning is wrong.** For Class B, IBR Condition 2, it says two HSA pages disagree about past rejections; both state the condition. The route shown is not affected, and the error is recorded in [`prototype/SOURCE.md`](prototype/SOURCE.md) until the review repository is corrected.
- **The As-Is model comes from a task analysis, not observation.** Its decision points and dead ends are from the review's walkthrough for one persona.
- **Jira CSV is untested in a live Jira.** It follows Atlassian's CSV import format (Issue Id / Parent Id), but no Jira account was used.
- **The forecast has no history.** It shows the method; replace the assumed velocity with the team's first three sprints.

## Licence

MIT. The prototype in `prototype/` is copied from my own MIT-licensed review repository. The BPMN XSDs in `schemas/bpmn/` are the OMG's published schemas, unmodified. HSA content quoted in scenarios and stories remains HSA's.
