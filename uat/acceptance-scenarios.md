# Acceptance scenarios for UAT

Generated from `features/` by `tools/generate.py`; do not edit by hand. Every scenario is listed with how it is verified. *Automated* scenarios run in CI against the prototype; in UAT they are re-run by a person on the UAT build. *Manual* scenarios need human judgement or assistive technology. *Specification* scenarios describe stories not built in the prototype; they become UAT scenarios when built.

The Result column is blank on purpose: no UAT has been run.

| ID | Scenario | Stories | Release | Verification | Result | Defect ref |
|---|---|---|---|---|---|---|
| UAT-01 | [A Class A importer answers only three questions](../features/executable/checker_questions.feature#L15) | S-05 | R1 | Automated |  |  |
| UAT-02 | [Continuing without an answer explains what to fix](../features/executable/checker_questions.feature#L41) | S-07 | R1 | Automated |  |  |
| UAT-03 | [A single-choice question asks for one option](../features/executable/checker_questions.feature#L48) | S-07 | R1 | Automated |  |  |
| UAT-04 | [Going back keeps my earlier answer](../features/executable/checker_questions.feature#L73) | S-09 | R1 | Automated |  |  |
| UAT-05 | [Not knowing the risk class blocks the route and points to HSA's tools](../features/executable/checker_questions.feature#L83) | S-04 | R1 | Automated |  |  |
| UAT-06 | [Completing the checker with the keyboard only](../features/executable/checker_questions.feature#L95) | S-10 | R1 | Automated |  |  |
| UAT-07 | [Class B importer and wholesaler with one FDA clearance (persona P1)](../features/executable/checker_result.feature#L15) | S-03, S-11, S-14, S-15, S-17 | R1 | Automated |  |  |
| UAT-08 | [For Class B, EU and TGA approvals count as one](../features/executable/checker_result.feature#L55) (2 examples) | S-11 | R1 | Automated |  |  |
| UAT-09 | [One failed condition rules out every Class B immediate route](../features/executable/checker_result.feature#L75) (4 examples) | S-11 | R1 | Automated |  |  |
| UAT-10 | [A manufacturer without a UEN needs one licence and ACRA registration first](../features/executable/checker_result.feature#L161) | S-03 | R1 | Automated |  |  |
| UAT-11 | [Conflicting HSA pages are flagged for the Class C expedited route ECR-2](../features/executable/checker_trust.feature#L16) | S-18 | R1 | Automated |  |  |
| UAT-12 | [P1's immediate route carries the forfeiture warning but no conflict warning](../features/executable/checker_trust.feature#L33) | S-18, S-19 | R1 | Automated |  |  |
| UAT-13 | [IBR Condition 2 carries no conflict warning, as its guide states the past-rejection condition](../features/executable/checker_trust.feature#L48) | S-18 | R1 | Automated |  |  |
| UAT-14 | [No forfeiture warning when no immediate route is recommended](../features/executable/checker_trust.feature#L63) | S-19 | R1 | Automated |  |  |
| UAT-15 | [Changing answers from the result starts again at the first question](../features/executable/checker_trust.feature#L105) | S-09 | R1 | Automated |  |  |
| UAT-16 | [The "Check device's route" button opens the checker](../features/spec/entry_and_upkeep.feature#L8) | S-01 | R1 | Specification |  |  |
| UAT-17 | [Old checker addresses redirect instead of returning 404](../features/spec/entry_and_upkeep.feature#L15) (2 examples) | S-01 | R1 | Specification |  |  |
| UAT-18 | [A broken link raises an alert within one day](../features/spec/entry_and_upkeep.feature#L26) | S-27 | R1 | Specification |  |  |
| UAT-19 | [Redirects that end on a working page are not reported](../features/spec/entry_and_upkeep.feature#L34) | S-27 | R1 | Specification |  |  |
| UAT-20 | [A screen reader announces each new question and the error](../features/spec/manual_uat.feature#L8) | S-10 | R1 | Manual |  |  |
| UAT-21 | [A regulatory specialist confirms the document checklist matches the route guide](../features/spec/manual_uat.feature#L16) | S-15 | R1 | Manual |  |  |
| UAT-22 | [A finance colleague can reproduce the total from HSA's fees page](../features/spec/manual_uat.feature#L23) | S-14 | R1 | Manual |  |  |
| UAT-23 | [Test participants understand the activity options](../features/spec/manual_uat.feature#L29) | S-03 | R1 | Manual |  |  |
| UAT-24 | [The progress counter never overstates the number of questions](../features/executable/checker_questions.feature#L25) (2 examples) | S-06 | R2 | Automated |  |  |
| UAT-25 | [The first question shows an upper bound, not a fixed total](../features/executable/checker_questions.feature#L37) | S-06 | R2 | Automated |  |  |
| UAT-26 | ["None of these" and an agency cannot both be ticked](../features/executable/checker_questions.feature#L56) | S-08 | R2 | Automated |  |  |
| UAT-27 | [Class C approvals granted via the EU-Australia MRA (persona P2)](../features/executable/checker_result.feature#L38) | S-12 | R2 | Automated |  |  |
| UAT-28 | [A failed condition closes the faster Class C routes it applies to](../features/executable/checker_result.feature#L97) (3 examples) | S-12 | R2 | Automated |  |  |
| UAT-29 | [Class D device with no reference approvals goes to the full route](../features/executable/checker_result.feature#L117) | S-13 | R2 | Automated |  |  |
| UAT-30 | [An excluded category or a past rejection rules out the Class D expedited route](../features/executable/checker_result.feature#L130) (3 examples) | S-13 | R2 | Automated |  |  |
| UAT-31 | [A Class D device containing a drug uses the drug-device fees](../features/executable/checker_result.feature#L149) | S-13 | R2 | Automated |  |  |
| UAT-32 | [A retailer needs no dealer's licence and no registration](../features/executable/checker_result.feature#L173) | S-21 | R2 | Automated |  |  |
| UAT-33 | [Import solely for re-export uses the Special Access Route](../features/executable/checker_result.feature#L185) | S-21 | R2 | Automated |  |  |
| UAT-34 | [A company that sells to end users and also re-exports gets both answers](../features/executable/checker_result.feature#L196) | S-21 | R2 | Automated |  |  |
| UAT-35 | [Quality system evidence is a choice of one, with a Class A declaration](../features/executable/checker_result.feature#L209) | S-16 | R2 | Automated |  |  |
| UAT-36 | [The tool says what it is and when its rules were read](../features/executable/checker_trust.feature#L11) | S-02 | R2 | Automated |  |  |
| UAT-37 | [Every source link opens the HSA page in a new tab](../features/executable/checker_trust.feature#L74) | S-20 | R2 | Automated |  |  |
| UAT-38 | [The answer can be printed or saved as PDF](../features/executable/checker_trust.feature#L84) | S-22 | R2 | Automated |  |  |
| UAT-39 | [The answer can be copied as text for a colleague](../features/executable/checker_trust.feature#L94) | S-23 | R2 | Automated |  |  |
| UAT-40 | [One edit to a route condition updates every page that shows it](../features/spec/entry_and_upkeep.feature#L40) | S-26 | R2 | Specification |  |  |
| UAT-41 | [A page cannot publish a condition that is not in the table](../features/spec/entry_and_upkeep.feature#L46) | S-26 | R2 | Specification |  |  |
| UAT-42 | [A rule change that alters a persona's route is held for review](../features/spec/entry_and_upkeep.feature#L52) | S-28 | R2 | Specification |  |  |
| UAT-43 | [Submitting an initial report returns a reference number on screen](../features/spec/adverse_event.feature#L14) | S-29 | R3 | Specification |  |  |
| UAT-44 | [Attachments are not limited by an email size cap](../features/spec/adverse_event.feature#L22) | S-29 | R3 | Specification |  |  |
| UAT-45 | [A missing required field is named before submission](../features/spec/adverse_event.feature#L28) | S-29 | R3 | Specification |  |  |
| UAT-46 | [The deadline follows from the event category](../features/spec/adverse_event.feature#L35) (3 examples) | S-30 | R3 | Specification |  |  |
| UAT-47 | [Finding an IMDRF code without leaving the form](../features/spec/adverse_event.feature#L47) | S-31 | R3 | Specification |  |  |
| UAT-48 | [A clinic nurse reports without choosing a hospital](../features/spec/adverse_event.feature#L54) | S-32 | R3 | Specification |  |  |
| UAT-49 | [Consent accepts only one answer](../features/spec/adverse_event.feature#L61) | S-33 | R3 | Specification |  |  |
| UAT-50 | [The landing page sends each reporter to the right form](../features/spec/adverse_event.feature#L68) (2 examples) | S-34 | R3 | Specification |  |  |
| UAT-51 | [A saved link restores my answers](../features/spec/take_away.feature#L6) | S-24 | R3 | Specification |  |  |
| UAT-52 | [A saved link made under older rules says so](../features/spec/take_away.feature#L14) | S-24 | R3 | Specification |  |  |
| UAT-53 | [Starting a SHARE application from the result](../features/spec/take_away.feature#L21) | S-25 | - | Specification |  |  |
