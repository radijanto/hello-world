---
name: prd-writer
description: Write a short, concise Product Requirements Document (PRD) with a TL;DR, user stories ("As a [user], I want to [task], so that [value]"), literal functional requirements, linked non-functional requirements, the analytics events to create, and automatable unit tests that verify each requirement. Flags features that are too complex. Use when the user asks for a PRD, product spec, feature requirements, or requirements doc.
---

# PRD Writer

Write a PRD that an engineer can build from and a QA can test against. Short beats thorough: cut anything that does not change what gets built.

## Process

1. **Gather the essentials.** From the request (and codebase, if relevant) identify: the target user(s), the problem, the feature scope, and what is out of scope. If a key fact is missing and can't be reasonably assumed, ask once; otherwise state the assumption in the PRD.
2. **Run the complexity check** (below) before writing.
3. **Write the PRD** using the template. Save it as `prds/<feature-slug>.md` unless the user names another location.
4. **Report back** with the file path and, if triggered, the complexity flag.

## Complexity check

Flag the PRD as **complex** if ANY of these are true:

- **Not decomposable:** the functionality cannot be broken into pieces that can each be built and tested independently.
- **Heavy dependencies:** it depends on many other systems, teams, services, migrations, or unbuilt features (rule of thumb: 3+ external dependencies, or any blocking dependency that doesn't exist yet).
- **Size:** it will likely take more than ~1,000 lines of code to implement (estimate from the number of screens, endpoints, data models, and integrations involved).

If flagged, put the warning block at the very top of the PRD AND tell the user directly in your reply. Name which criteria triggered it and suggest how to split the feature into smaller, independently testable PRDs. Do not silently shrink scope.

## Writing rules

- **Functional requirements are literal.** Each one describes a single observable behavior: "When the user clicks Save with an empty title, the form shows the error 'Title is required' and does not submit." Not "The form should validate input properly."
- One behavior per requirement, each independently testable. Use "must". No "should", "may", "etc.", "user-friendly", "fast", or other vague terms.
- **Every non-functional requirement links to the FR(s) it constrains** and has a measurable threshold (e.g., "p95 latency < 300 ms", "WCAG 2.1 AA", "works offline for 24 h").
- **Events:** list each analytics event to create, in `object_action` snake_case (e.g., `invoice_downloaded`), with its trigger and properties. Link each to the FR that fires it.
- **Unit tests:** write at least one automatable test per FR, and one per NFR or event where it can be checked in an automated test (e.g., a latency budget in a perf test, an event fired with the right properties). Each test names the requirement it verifies and states Given/When/Then with concrete inputs and expected outputs, so it can be turned directly into test code with no judgment calls. Cover the main edge case of each FR (empty, invalid, boundary, unauthorized). If something can't be automated, say why under Assumptions & open questions instead of adding a manual test.
- **User stories** strictly follow: "As a [user], I want to [task], so that [value]." One per distinct user goal.
- Keep the whole PRD to roughly one page. Prefer tables and bullets over prose.

## Template

```markdown
# PRD: <Feature name>

> ⚠️ **Complexity flag:** <criteria triggered: not decomposable / heavy dependencies / >1,000 LOC>. <one-line reason>. **Suggested split:** <PRD A>, <PRD B>, ...
<!-- Include the block above only if the complexity check is triggered. -->

## TL;DR
<2–3 sentences: what we're building, for whom, and why.>

## User stories
- **US-1:** As a <user>, I want to <task>, so that <value>.
- **US-2:** ...

## Functional requirements
| ID | Requirement | Story |
|----|-------------|-------|
| FR-1 | When <trigger/condition>, the system must <exact observable behavior>. | US-1 |
| FR-2 | ... | US-1 |

## Non-functional requirements
| ID | Requirement (measurable) | Applies to |
|----|--------------------------|------------|
| NFR-1 | <e.g., Search results must return in < 300 ms at p95.> | FR-2 |

## Events
| Event name | Fired when | Properties | FR |
|------------|-----------|------------|----|
| `<object_action>` | <exact trigger> | `<prop>`: <type> — <meaning> | FR-1 |

## Unit tests
| ID | Verifies | Given | When | Then |
|----|----------|-------|------|------|
| UT-1 | FR-1 | <concrete starting state/input> | <action> | <exact expected output/state> |
| UT-2 | FR-1 (edge) | ... | ... | ... |
| UT-3 | EV `<object_action>` | ... | ... | Event fired once with `<prop>` = <value> |

## Out of scope
- <What this PRD explicitly does not cover.>

## Assumptions & open questions
- <Assumption made or question to resolve.>
```
