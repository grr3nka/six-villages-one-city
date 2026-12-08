"""Checks every village's timeline.csv against its facts.csv.

A timeline moment is only allowed when it points at a real, dated fact of the
same village, so a time jump can never bring in history we did not source.
For each row it checks:
  1. the fact_id exists in that village's facts.csv;
  2. the fact has a date, and the timeline's date is the same;
  3. the year is a number and falls inside the fact's date;
  4. the theme is one of THEMES;
  5. the source_url is the fact's source_url.
It also prints how many moments are still unchecked (empty checked_by).

Usage:  python3 tools/check_timelines.py            (all villages)
        python3 tools/check_timelines.py stratum    (one village)
Exit code 1 when a problem is found, so it can run in a test or CI step.
Python standard library only.
"""
import csv, re, sys
from pathlib import Path

VILLAGES_DIR = Path(__file__).resolve().parent.parent / "villages"
THEMES = {"city", "housing", "work", "war", "faith", "sport", "water", "nature", "art"}


def years_in(date_text):
    """'1930s-1950s' -> [1930, 1950]; '13th century' -> [1200, 1299]."""
    m = re.search(r"(\d{1,2})(?:st|nd|rd|th)\s+century", date_text)
    centuries = [int(c) for c in re.findall(r"(\d{1,2})(?:st|nd|rd|th)", date_text)]
    if m and centuries:
        return [(min(centuries) - 1) * 100, max(centuries) * 100 - 1]
    years = [int(y) for y in re.findall(r"\d{4}", date_text)]
    return [min(years), max(years)] if years else []


def check(village):
    folder = VILLAGES_DIR / village
    tl_path = folder / "timeline.csv"
    if not tl_path.exists():
        return [f"{village}: no timeline.csv"], 0, 0
    with open(folder / "facts.csv", newline="", encoding="utf-8") as f:
        facts = {r["id"].strip(): r for r in csv.DictReader(f) if r.get("id")}
    problems, rows, unchecked = [], 0, 0
    with open(tl_path, newline="", encoding="utf-8") as f:
        for n, row in enumerate(csv.DictReader(f), start=2):
            rows += 1
            where = f"{village}/timeline.csv line {n} ({row.get('fact_id')})"
            fact = facts.get((row.get("fact_id") or "").strip())
            if not fact:
                problems.append(f"{where}: fact id not in {village}/facts.csv")
                continue
            fdate = (fact.get("date") or "").strip()
            if not fdate:
                problems.append(f"{where}: the fact has no date, so it cannot be a time-jump moment")
            elif (row.get("date") or "").strip() != fdate:
                problems.append(f"{where}: date '{row.get('date')}' differs from the fact's date '{fdate}'")
            span = years_in(fdate)
            try:
                year = int(row.get("year", ""))
                if span and not span[0] <= year <= span[1]:
                    problems.append(f"{where}: year {year} is outside the fact's date '{fdate}'")
            except ValueError:
                problems.append(f"{where}: year '{row.get('year')}' is not a number")
            if row.get("theme") not in THEMES:
                problems.append(f"{where}: theme '{row.get('theme')}' is not one of {sorted(THEMES)}")
            if (row.get("source_url") or "").strip() != (fact.get("source_url") or "").strip():
                problems.append(f"{where}: source_url differs from the fact's source_url")
            if not (row.get("checked_by") or "").strip():
                unchecked += 1
    return problems, rows, unchecked


def main():
    names = sys.argv[1:] or sorted(p.name for p in VILLAGES_DIR.iterdir()
                                   if p.is_dir() and not p.name.startswith(("_", ".")))
    all_problems = []
    for v in names:
        problems, rows, unchecked = check(v)
        all_problems += problems
        print(f"{v:10} {rows:3} moments, {unchecked:3} not checked by a person yet, "
              f"{len(problems)} problem(s)")
    for p in all_problems:
        print("  -", p)
    sys.exit(1 if all_problems else 0)


if __name__ == "__main__":
    main()
