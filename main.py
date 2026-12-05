#!/usr/bin/env python3
"""
Advent of Code Manager
Handles creating new day folders, downloading inputs, running and submitting
solutions, and tracking stars in the README
"""

import argparse
import importlib.util
import os
import re
import sys
import time
import traceback
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime
from pathlib import Path
from typing import Optional

import progress

ROOT = Path(__file__).parent

# Starting in 2025, Advent of Code runs for 12 days instead of 25.
FIRST_SHORT_YEAR = 2025


def get_current_year() -> int:
    """Get the current year."""
    return datetime.now().year


def days_in_year(year: int) -> int:
    """Number of puzzle days in the given year's event."""
    return 12 if year >= FIRST_SHORT_YEAR else 25


def get_current_day(year: int) -> int:
    """Get the current day in December, or the last day if not December."""
    today = datetime.now()
    last_day = days_in_year(year)
    if today.month == 12 and today.year == year:
        return min(today.day, last_day)
    return last_day


def check_day(day: int, year: int) -> None:
    """Exit with an error if day isn't a valid puzzle day for year."""
    last_day = days_in_year(year)
    if not 1 <= day <= last_day:
        print(f"❌ Error: {year} has days 1-{last_day}, got {day}")
        sys.exit(1)


def day_folder(day: int, year: int) -> Path:
    return ROOT / f"aoc{year}" / f"day{day}"


def get_session_cookie() -> Optional[str]:
    """Get AOC session cookie from AOC_SESSION or the .aoc_session file."""
    session = os.getenv("AOC_SESSION")
    if session:
        return session

    session_file = ROOT / ".aoc_session"
    if session_file.exists():
        return session_file.read_text().strip()

    return None


def aoc_request(path: str, data: Optional[dict] = None) -> Optional[str]:
    """
    GET (or POST, when data is given) an adventofcode.com page as the user.

    Returns:
        Response body, or None after printing why the request failed
    """
    session_cookie = get_session_cookie()
    if not session_cookie:
        print("⚠️  AOC session cookie not found")
        print("   Set AOC_SESSION environment variable or create .aoc_session file")
        return None

    headers = {
        "User-Agent": "github.com/ItsMacto/Advent-of-Code-2025",
        "Cookie": f"session={session_cookie}",
    }
    body = urllib.parse.urlencode(data).encode() if data is not None else None

    try:
        req = urllib.request.Request(
            f"https://adventofcode.com{path}", data=body, headers=headers
        )
        with urllib.request.urlopen(req, timeout=10) as response:
            text = response.read().decode("utf-8")
    except urllib.error.HTTPError as e:
        if e.code == 404:
            print(f"❌ Error: {path} not found (not unlocked yet?)")
        elif e.code in (400, 401):
            print("❌ Error: Invalid or expired session cookie")
        else:
            print(f"❌ HTTP Error {e.code}: {e.reason}")
        return None
    except urllib.error.URLError as e:
        print(f"❌ Error contacting adventofcode.com: {e.reason}")
        return None

    # Pages other than /input still load when logged out, just without your data.
    if "/auth/login" in text:
        print("❌ Error: Invalid or expired session cookie")
        return None
    return text


def download_input(day: int, year: int) -> Optional[str]:
    text = aoc_request(f"/{year}/day/{day}/input")
    return text.strip() if text is not None else None


def fetch_stars(day: int, year: int) -> Optional[int]:
    """Number of stars (0-2) the user has earned on a day, per the puzzle page."""
    page = aoc_request(f"/{year}/day/{day}")
    if page is None:
        return None
    return min(page.count("Your puzzle answer was"), 2)


def save_input(day: int, year: int, force: bool = False) -> bool:
    """Download and write input.txt for an existing day folder."""
    input_file = day_folder(day, year) / "input.txt"
    if input_file.exists() and input_file.stat().st_size > 0 and not force:
        print(f"⚠️  {input_file} already has input (use --force to overwrite)")
        return True

    print(f"📥 Downloading input for {year} day {day}...")
    content = download_input(day, year)
    if content is None:
        return False

    input_file.write_text(content)
    print("✅ Saved input.txt")
    return True


def create_day(day: int, year: int) -> None:
    """Create a new day folder with boilerplate files and auto-download input."""
    check_day(day, year)
    folder = day_folder(day, year)

    if folder.exists():
        print(f"⚠️  Day {day} already exists at {folder}")
        return

    folder.mkdir(parents=True)
    (folder / f"day{day}.py").write_text((ROOT / "boilerplate.py").read_text())
    (folder / "test.txt").touch()
    (folder / "input.txt").touch()

    print(f"✅ Created day {day} for {year}")
    print(f"   - day{day}.py")
    print("   - test.txt")
    print()

    if not save_input(day, year):
        print("⚠️  Left input.txt empty - run `download` once it's available")


def download_day(day: int, year: int, force: bool) -> None:
    check_day(day, year)
    if not day_folder(day, year).exists():
        print(f"❌ Day {day} not found. Create it first with: "
              f"uv run main.py create {day} -y {year}")
        sys.exit(1)
    if not save_input(day, year, force):
        sys.exit(1)


def load_solution(day: int, year: int):
    """Import a day's module, exiting if it's missing or lacks star1/star2."""
    check_day(day, year)
    day_file = day_folder(day, year) / f"day{day}.py"

    if not day_file.exists():
        print(f"❌ Day {day} not found. Create it first with: "
              f"uv run main.py create {day} -y {year}")
        sys.exit(1)

    spec = importlib.util.spec_from_file_location(f"aoc{year}.day{day}", day_file)
    if spec is None or spec.loader is None:
        print(f"❌ Failed to load day{day}")
        sys.exit(1)

    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)

    if not hasattr(module, "star1") or not hasattr(module, "star2"):
        print(f"❌ day{day}.py must contain star1() and star2() functions")
        sys.exit(1)
    return module


def run_day(day: int, year: int) -> None:
    """Run a specific day's solution."""
    module = load_solution(day, year)

    print(f"🎄 Running {year} Day {day}:")
    for n, star in ((1, module.star1), (2, module.star2)):
        try:
            print(f"  ⭐ Star {n}: {star()}")
        except Exception as e:
            print(f"  ❌ Star {n} failed: {e}")
            traceback.print_exc()


def record_stars(day: int, year: int, stars: int) -> None:
    progress.update(get_current_year(), days_in_year, year, day, stars)
    print(f"📝 README: {year} day {day} has {'⭐' * stars or 'no stars'}")


def submit_day(day: int, year: int) -> None:
    """Submit the next unsolved part's answer and record the star if right."""
    module = load_solution(day, year)

    stars = fetch_stars(day, year)
    if stars is None:
        sys.exit(1)
    if stars == 2:
        print(f"✅ {year} day {day} is already fully solved")
        record_stars(day, year, stars)
        return

    part = stars + 1
    if part == 2 and day == days_in_year(year):
        # The last day's second star is awarded for finishing every other
        # puzzle; the site submits it with a placeholder answer of 0.
        answer = "0"
    else:
        print(f"🎄 Running {year} Day {day} part {part}...")
        answer = str(getattr(module, f"star{part}")())
        if answer in ("", "0", "None"):
            print(f"❌ star{part}() returned {answer!r}; not submitting")
            sys.exit(1)

    reply = input(f"Submit {answer} for {year} day {day} part {part}? [y/N] ")
    if reply.strip().lower() != "y":
        print("Not submitted")
        return

    page = aoc_request(f"/{year}/day/{day}/answer",
                       {"level": part, "answer": answer})
    if page is None:
        sys.exit(1)

    article = re.search(r"<article>(.*?)</article>", page, re.S)
    message = re.sub(r"<[^>]+>", "", article.group(1) if article else page)
    print(" ".join(message.split()))

    if "That's the right answer" in page:
        record_stars(day, year, part)
    elif "solving the right level" in page:
        # Already solved elsewhere (e.g. on the website); trust the site's count.
        stars = fetch_stars(day, year)
        if stars is not None:
            record_stars(day, year, stars)
    else:
        sys.exit(1)


def sync_year(year: int) -> None:
    """Pull star counts from adventofcode.com for each day folder in a year."""
    year_folder = ROOT / f"aoc{year}"
    days = sorted(int(p.name[3:]) for p in year_folder.glob("day*")
                  if p.name[3:].isdigit()) if year_folder.exists() else []
    if not days:
        print(f"⚠️  No day folders for {year}")
    for day in days:
        stars = fetch_stars(day, year)
        if stars is None:
            sys.exit(1)
        record_stars(day, year, stars)
        time.sleep(1)  # Be polite to the AoC servers.


def main() -> None:
    """Main entry point with argument parsing."""
    parser = argparse.ArgumentParser(
        description="Advent of Code Multi-Year Manager",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  uv run main.py create 5              # Create day 5 for current year
  uv run main.py create 5 -y 2024      # Create day 5 for 2024
  uv run main.py download 5            # (Re)download day 5 input
  uv run main.py download 5 --force    # Overwrite an existing input
  uv run main.py run                   # Run current day of current year
  uv run main.py run 3 -y 2024         # Run day 3 of 2024
  uv run main.py submit 5              # Submit next unsolved part of day 5
  uv run main.py sync                  # Pull this year's stars into README
        """,
    )

    subparsers = parser.add_subparsers(dest="command", help="Command to execute")

    year_help = "Year (default: current year)"

    create_parser = subparsers.add_parser("create", help="Create a new day")
    create_parser.add_argument("day", type=int, help="Day number")
    create_parser.add_argument("-y", "--year", type=int, help=year_help)

    download_parser = subparsers.add_parser(
        "download", help="Download input for an existing day"
    )
    download_parser.add_argument(
        "day", type=int, nargs="?", help="Day number (default: current day)"
    )
    download_parser.add_argument("-y", "--year", type=int, help=year_help)
    download_parser.add_argument(
        "-f", "--force", action="store_true", help="Overwrite existing input.txt"
    )

    run_parser = subparsers.add_parser("run", help="Run a day's solution")
    run_parser.add_argument(
        "day", type=int, nargs="?", help="Day number (default: current day)"
    )
    run_parser.add_argument("-y", "--year", type=int, help=year_help)

    submit_parser = subparsers.add_parser(
        "submit", help="Submit the next unsolved part and record the star"
    )
    submit_parser.add_argument(
        "day", type=int, nargs="?", help="Day number (default: current day)"
    )
    submit_parser.add_argument("-y", "--year", type=int, help=year_help)

    sync_parser = subparsers.add_parser(
        "sync", help="Update README stars from adventofcode.com"
    )
    sync_parser.add_argument("-y", "--year", type=int, help=year_help)

    args = parser.parse_args()

    year = getattr(args, "year", None)
    if year is None:
        year = get_current_year()
    day = getattr(args, "day", None)
    if day is None:
        day = get_current_day(year)

    if args.command == "create":
        create_day(day, year)
        progress.update(get_current_year(), days_in_year)
    elif args.command == "download":
        download_day(day, year, args.force)
    elif args.command == "submit":
        submit_day(day, year)
    elif args.command == "sync":
        sync_year(year)
    else:
        run_day(day, year)


if __name__ == "__main__":
    main()
