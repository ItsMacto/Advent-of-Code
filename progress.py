"""
Star tracking for the README progress section.

The section between START and END is rewritten on every update: the current
year is shown at the top, and every other year is folded into a collapsed
"Past years" archive. Anything outside the markers is left untouched.
"""

import re
from pathlib import Path

README = Path(__file__).parent / "README.md"
START = "<!-- progress:start -->"
END = "<!-- progress:end -->"
STAR = "⭐️"

_YEAR = re.compile(r"(?:###|<summary>).*?\b(\d{4})\b")
_DAY = re.compile(r"^- Day (\d+):")

# {year: {day: stars}}
Progress = dict[int, dict[int, int]]


def parse(section: str) -> Progress:
    progress: Progress = {}
    year = None
    for line in section.splitlines():
        if m := _YEAR.search(line):
            year = int(m.group(1))
            progress.setdefault(year, {})
        elif year is not None and (m := _DAY.match(line)):
            progress[year][int(m.group(1))] = line.count("⭐")
    return progress


def _days(stars: dict[int, int], num_days: int) -> list[str]:
    return [f"- Day {d}: {STAR * stars.get(d, 0)}".rstrip()
            for d in range(1, num_days + 1)]


def render(progress: Progress, current_year: int, days_in_year) -> str:
    current = progress.get(current_year, {})
    total = 2 * days_in_year(current_year)
    lines = [
        START,
        f"### 🎄 {current_year} — {sum(current.values())}/{total} {STAR}",
        "",
        *_days(current, days_in_year(current_year)),
    ]

    past = sorted((y for y in progress if y != current_year), reverse=True)
    if past:
        lines += ["", "### Past years"]
    for year in past:
        stars = progress[year]
        total = 2 * days_in_year(year)
        lines += [
            "",
            f"<details><summary>{year} — {sum(stars.values())}/{total} {STAR}"
            "</summary>",
            "",
            *_days(stars, days_in_year(year)),
            "",
            "</details>",
        ]
    lines.append(END)
    return "\n".join(lines)


def update(current_year: int, days_in_year, year: int | None = None,
           day: int | None = None, stars: int = 0) -> None:
    """
    Re-render the README progress section, optionally recording stars first.

    Recorded stars never decrease, so re-syncing can't erase progress.
    """
    text = README.read_text()
    try:
        head, rest = text.split(START, 1)
        section, tail = rest.split(END, 1)
    except ValueError:
        raise SystemExit(f"❌ README.md is missing the {START} / {END} markers")

    progress = parse(section)
    progress.setdefault(current_year, {})
    if year is not None and day is not None:
        year_stars = progress.setdefault(year, {})
        year_stars[day] = max(year_stars.get(day, 0), stars)

    new_text = head + render(progress, current_year, days_in_year) + tail
    if new_text != text:
        README.write_text(new_text)
