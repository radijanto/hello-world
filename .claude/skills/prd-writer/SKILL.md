---
name: prd-writer
description: Write a short, concise Product Requirements Document (PRD) with a TL;DR, user stories ("As a [user], I want to [task], so that [value]"), literal functional requirements, non-functional requirements, the analytics events to create, and automatable unit tests that verify the requirements. Flags features that are too complex. Use when the user asks for a PRD, product spec, feature requirements, or requirements doc.
---

# PRD Writer

Write a PRD that an engineer can build from and a QA can test against. Short beats thorough: cut anything that does not change what gets built.

**Match the style of `reference-prd.md` in this folder.** It is the user's approved example: plain bullets and short lines, no tables, no requirement IDs, no extra sections.

## Process

1. **Gather the essentials.** From the request (and codebase, if relevant) identify the target user(s), the problem and the feature scope. If a key fact is missing and can't be reasonably assumed, ask once; otherwise list the assumption under Open questions.
2. **Run the complexity check** (below) before writing.
3. **Write the PRD** using the template. Save it as `prds/<feature-slug>.md` unless the user names another location.
4. **Report back** with the file path, the open questions, and the complexity flag if triggered.

## Complexity check

Flag the PRD as **complex** if ANY of these are true:

- **Not decomposable:** the functionality cannot be broken into pieces that can each be built and tested independently.
- **Heavy dependencies:** it depends on many other systems, teams, services, migrations, or unbuilt features (rule of thumb: 3+ external dependencies, or any blocking dependency that doesn't exist yet).
- **Size:** it will likely take more than ~1,000 lines of code to implement (estimate from the number of screens, endpoints, data models, and integrations involved).

If flagged, put the warning line at the very top of the PRD AND tell the user directly in your reply. Name which criteria triggered it and suggest how to split the feature into smaller, independently testable PRDs. Do not silently shrink scope.

## Writing rules

- **Never use tables.** Use bold section labels, plain paragraphs and `-` bullets only.
- **No IDs** (no US-1, FR-1, UT-1) and no cross-reference links between sections.
- **TL;DR:** 1–2 sentences.
- **User stories:** one paragraph each, strictly "As a [user], I want to [task], so that [value]." One per distinct user goal.
- **Functional requirements:** one bullet per behavior, stated literally and concretely (exact labels, defaults, and what happens with missing or invalid data). Short behaviors can be one line, like "Sorting on all fields."
- **Non-functional requirements:** one bullet each; include a measurable threshold where one applies.
- **Events:** one line each, `event_name - when it fires`. Use `object_action` snake_case. Add properties only if the user asks or they're essential.
- **Unit tests:** one bullet per automatable test, written as "Given …, when …, then …" with concrete values. Cover each functional requirement and its main edge case (empty, missing, invalid), and any non-functional requirement or event that can be checked automatically.
- **Open questions:** only include the section if there are real unknowns. Keep each to one line.
- Keep the whole PRD to roughly one page.

## Template

```markdown
# PRD: <Feature name>

> ⚠️ **Complexity flag:** <criteria triggered>. <one-line reason>. Suggested split: <PRD A>, <PRD B>.
<!-- Include the line above only if the complexity check is triggered. -->

**TL;DR**
<1–2 sentences: what it is and who it's for.>

**User stories**
As a <user>, I want to <task>, so that <value>.

As a <user>, I want to <task>, so that <value>.

**Functional requirement**
- <Literal behavior.>
- <Literal behavior.>

**Non-functional requirement**
- <Measurable constraint.>

**Events**
<event_name> - <when it fires>
<event_name> - <when it fires>

**Unit tests**
- Given <state>, when <action>, then <exact result>.
- Given <state>, when <action>, then <exact result>.

**Open questions**
- <Unknown that blocks or changes the build.>
```
