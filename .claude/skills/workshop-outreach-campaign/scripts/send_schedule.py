#!/usr/bin/env python3
"""Compute the 3-touch outreach send schedule for a workshop.

Usage:
    python3 send_schedule.py "YYYY-MM-DD HH:MM" [--tz America/New_York] [--today YYYY-MM-DD]

Prints the workshop's weekday-confirmed date plus the 2-week, 1-week and
1-day send dates, flagging weekends, past dates and Monday workshops.
"""
import argparse
import sys
from datetime import date, datetime, timedelta

try:
    from zoneinfo import ZoneInfo
except ImportError:  # pragma: no cover
    ZoneInfo = None

TZ_ABBR = {
    "America/New_York": "ET", "America/Chicago": "CT", "America/Denver": "MT",
    "America/Phoenix": "MST", "America/Los_Angeles": "PT",
    "America/Anchorage": "AKT", "Pacific/Honolulu": "HT",
}


def fmt(d: date) -> str:
    return d.strftime("%A, %B %-d, %Y")


def nearest_school_day(d: date, prefer_earlier: bool) -> date:
    """Move a weekend date to Friday (earlier) or Monday (later)."""
    if d.weekday() == 5:  # Saturday
        return d - timedelta(days=1) if prefer_earlier else d + timedelta(days=2)
    if d.weekday() == 6:  # Sunday
        return d - timedelta(days=2) if prefer_earlier else d + timedelta(days=1)
    return d


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("when", help='Workshop start, e.g. "2027-01-21 16:00"')
    p.add_argument("--tz", default=None, help="IANA time zone, e.g. America/New_York")
    p.add_argument("--today", default=None, help="Override today's date (YYYY-MM-DD)")
    a = p.parse_args()

    try:
        start = datetime.strptime(a.when.strip(), "%Y-%m-%d %H:%M")
    except ValueError:
        print('ERROR: use the format "YYYY-MM-DD HH:MM" (24-hour clock).', file=sys.stderr)
        return 2

    tz_label = "(time zone not given: ask the user)"
    if a.tz:
        if ZoneInfo is None:
            tz_label = a.tz
        else:
            try:
                ZoneInfo(a.tz)
                tz_label = TZ_ABBR.get(a.tz, a.tz)
            except Exception:
                print(f"WARNING: unknown time zone '{a.tz}'.", file=sys.stderr)
                tz_label = a.tz

    today = date.fromisoformat(a.today) if a.today else date.today()
    wd = start.date()

    print(f"Workshop: {fmt(wd)} at {start.strftime('%-I:%M %p')} {tz_label}")
    if wd < today:
        print("FLAG: the workshop date is in the past. Check the date.")
    print()
    print(f"{'Touch':<25}{'Send date':<32}Notes")

    touches = [("1. 2-week announcement", 14, True),
               ("2. 1-week reminder", 7, True),
               ("3. 1-day reminder", 1, True)]
    for label, days, prefer_earlier in touches:
        send = wd - timedelta(days=days)
        notes = []
        if send.weekday() >= 5:
            alt = nearest_school_day(send, prefer_earlier)
            if days == 1 and wd.weekday() == 0:
                notes.append(f"Monday workshop: send {fmt(alt)} afternoon, plus an optional "
                             f"same-day morning nudge on {fmt(wd)}")
            else:
                notes.append(f"Falls on a weekend. Suggest {fmt(alt)} "
                             f"(or Sunday evening if your community reads email then)")
        if send < today:
            notes.append("ALREADY PASSED: compress the sequence")
        elif send == today:
            notes.append("Send today")
        print(f"{label:<25}{fmt(send):<32}{'; '.join(notes)}")

    days_out = (wd - today).days
    if 0 <= days_out < 14:
        print()
        print(f"NOTE: only {days_out} day(s) until the workshop. Recommend: one combined "
              "announcement now"
              + (", the 1-week reminder as planned" if days_out > 8 else "")
              + ", and the 1-day reminder.")
    print()
    print("Best send windows for educators: Tue–Thu around 6:30–7:30 AM or 3:30–5 PM "
          "local, or Sunday 6–8 PM.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
