# hello-world
test project


What about this file?

Hello Everyone!

This is Raymond's test project, first-time Github user. Looking forward to creating more wonderful projects here!

## Claude agent skills: workshop outreach

`.claude/skills/` contains skills that draft outreach for our edtech non-profit's
workshops, written for teachers and instructional coaches.

| Skill | What it does |
|---|---|
| `workshop-outreach-campaign` | Full sequence: send schedule plus the 2-week, 1-week, and 1-day messages |
| `workshop-outreach-2-week` | Announcement and invitation only |
| `workshop-outreach-1-week` | Mid-campaign reminder with a fresh angle |
| `workshop-outreach-1-day` | Short, logistics-first final reminder |

**Example prompt:** "Draft outreach for our workshop *Using AI to Differentiate
Reading Passages* with Dana Reyes on Jan 21, 2027 at 4 PM ET. Link:
https://zoom.us/j/1234567890"

Each touch is written in three mediums (by default all of them; ask for only some
if you want, e.g. "just the DMs"):

- **Email:** 3 subject lines, preview text, and the body
- **Direct/private message:** personal, plain-text notes from you to individual members
- **Short posts:** a Facebook group post and a Reddit post, with later touches as
  comments on the same thread

The shared guide for each medium is `workshop-outreach-campaign/references/mediums.md`.
