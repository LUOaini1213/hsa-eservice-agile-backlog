# Stakeholder map

> These are **roles that would typically exist** for a service like this, inferred from public pages. No person or team at HSA or elsewhere was identified, contacted or consulted. In a real engagement the first inception session would replace this page with named people.

## Power / interest grid

```mermaid
quadrantChart
    title Stakeholders by influence and interest, assumed roles
    x-axis Low interest --> High interest
    y-axis Low influence --> High influence
    quadrant-1 Manage closely
    quadrant-2 Keep satisfied
    quadrant-3 Monitor
    quadrant-4 Keep informed
    Product owner: [0.85, 0.9]
    Regulatory policy lead: [0.6, 0.85]
    Guidance content owner: [0.8, 0.6]
    SHARE system owner: [0.45, 0.75]
    Digital standards and accessibility: [0.35, 0.55]
    Applicants P1 and P2: [0.9, 0.35]
    Dealers reporting events P3: [0.7, 0.3]
    Clinics and users P4: [0.5, 0.15]
    Consultants and trade bodies: [0.55, 0.25]
    Enquiry helpdesk: [0.65, 0.4]
```

## Roles, interests and what each needs from this work

| Role (assumed) | Interest | Concern to address | Involve in |
|---|---|---|---|
| Product owner / service owner | Fewer enquiries and rejected applications | Value per release; risk of advice-like answers | Vision, prioritisation, sprint reviews, UAT sign-off |
| Regulatory policy lead | Rules stated correctly | Checker oversimplifying or contradicting guidance | Rule walkthrough (workshop session 4), S-18, S-26 sign-off |
| Guidance content owner | Pages stay consistent and current | Extra maintenance | S-26, S-27, S-28; Definition of Done |
| SHARE system owner | Clean hand-off into applications | Integration demands (S-25) | Discovery spike before S-25 is split |
| Digital standards / accessibility | Conformance with government design and WCAG | Late findings | Definition of Done; UAT accessibility scenarios |
| Enquiry helpdesk | Fewer repeat questions | New questions about the tool itself | Persona validation; feedback channel |
| Applicants (P1, P2) | Fast, safe answer | Being misled by a wrong route | Usability tests; UAT participants |
| Dealers (P3), clinics (P4) | Simple, acknowledged reporting | Deadlines; extra fields | R3 discovery and UAT |
| Consultants and trade bodies | Clients understand requirements | Tool replacing paid advice | Keep informed; release notes |

## RACI for key decisions (proposed)

| Decision | Responsible | Accountable | Consulted | Informed |
|---|---|---|---|---|
| Release scope and order | Business analyst | Product owner | Policy lead, delivery team | All |
| Rule wording and stricter readings | Business analyst | Policy lead | Content owner | Product owner |
| Acceptance of a story | Delivery team | Product owner | Business analyst | — |
| UAT sign-off | UAT lead (BA) | Product owner | Policy lead, accessibility | Helpdesk |
