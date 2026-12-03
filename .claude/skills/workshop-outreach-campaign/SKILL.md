---
name: workshop-outreach-campaign
description: Drafts the full outreach sequence for an upcoming edtech non-profit workshop aimed at teachers and instructional coaches — a 2-week announcement, a 1-week reminder, and a 1-day-before reminder — from the topic, facilitator, date/time, and meeting link. Use whenever the user wants workshop promotion, invitation, reminder, or outreach messages (email, newsletter, text, or social) for educators, or says things like "draft outreach for our next workshop" or "write the reminders for the session on X".
---

# Workshop Outreach Campaign

Produce a complete, ready-to-send 3-touch outreach sequence for one workshop,
written for **teachers and instructional coaches** on behalf of an edtech
non-profit.

| Touch | Sends | Job | Detailed guide |
|---|---|---|---|
| 1. Announcement | 14 days before | Make them want to come; get it on their calendar | `../workshop-outreach-2-week/SKILL.md` |
| 2. Reminder | 7 days before | Re-engage with a fresh angle; invite them to bring a colleague | `../workshop-outreach-1-week/SKILL.md` |
| 3. Final reminder | 1 day before | Logistics: when, where, link, what to bring | `../workshop-outreach-1-day/SKILL.md` |

Read `references/audience-and-voice.md` before drafting. It applies to all three
touches. Read each touch's SKILL.md for its specific structure and length. See
`references/example-campaign.md` for a complete worked example.

## Step 1 — Collect inputs

**Required** (the user normally provides these):
- Workshop **topic** or title
- **Facilitator** name (and role or credentials if given)
- **Date and time**, *with time zone*
- **Meeting link** (Zoom, Meet, Teams, or a registration page)

If any required input is missing, ask for it in one short message. If the
time zone is missing, ask, because teachers join from different time zones and a
missing zone causes no-shows.

**Optional.** Use these if given; otherwise leave a clearly marked `[placeholder]`
and don't hold up the draft:
- Organization name and sender name or signature
- Duration or end time (default assumption: 60 minutes; say you assumed it)
- 1–3 sentence description or learning outcomes
- Intended grade band or subject area
- Facilitator bio or a line about their classroom experience
- Cost (never say "free" unless the user said so)
- PD hours, CEUs, or a certificate of attendance (never invent these)
- Whether a recording will be shared (never promise one unless told)
- Registration link if it is separate from the meeting link
- Channel(s): email is the default; also produce the short version for text,
  social, or community chat (see Step 3)

## Step 2 — Work out the send schedule

Run the helper to get exact send dates and weekend or timing flags:

```bash
python3 .claude/skills/workshop-outreach-campaign/scripts/send_schedule.py "2027-01-21 16:00" --tz "America/New_York"
```

(If you run it from inside the skill folder, the path is `scripts/send_schedule.py`.)
It prints each send date and flags:
- a send that lands on a **weekend** (it suggests the nearest school day)
- a send date that is **already in the past** (late start: say so and offer a compressed
  sequence, such as merging the 2-week and 1-week touches into one "coming up" message)
- a **1-day reminder that falls on a Sunday** because the workshop is on a Monday
  (suggest sending Friday afternoon, plus an optional same-day morning nudge)

Include the schedule at the top of the output. Mention that school holidays and
breaks (winter break, spring break, state testing windows) may affect
open rates, and ask about them if the date is close to one.

## Step 3 — Draft the three messages

For each touch, follow its SKILL.md and produce:

1. **Send date**
2. **Subject line**: 3 options, ≤ 50 characters each
3. **Preview text**: ≤ 90 characters; it continues the subject line and does not repeat it
4. **Email body**
5. **Short version**: ≤ 280 characters, for text, social, Slack, Teams, or WhatsApp community channels

Keep facts identical across all three (title, facilitator spelling, date, time,
zone, link). Make each touch add something new. Don't repeat the announcement
with "reminder" in front of it.

## Step 4 — Quality check before returning

Run through `references/checklist.md` and fix anything that fails. Then return:

```
## Send schedule
(table from the script, plus any flags)

## Touch 1 — 2 weeks out · <date>
...
## Touch 2 — 1 week out · <date>
...
## Touch 3 — 1 day before · <date>
...

## Placeholders to fill
(bulleted list of every [placeholder] left in the drafts, or "None")
```

Save the output to a file only if the user asks. Otherwise return it inline so
they can paste it into their email tool.
