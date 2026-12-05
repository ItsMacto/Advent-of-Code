# Advent of Code

My solutions for [Advent of Code](https://adventofcode.com/) in Python with set up tools/utils for multiple years.

A rule for myself is I am going to **use no AI besides Copilot tab completions** and no hinting at what I want to solve with comments. Only after I solve it myself will I go back and see better ways of doing it with an LLM.

## Progress

Stars update automatically when `submit` gets a right answer.

<!-- progress:start -->
### 🎄 2026 — 3/24 ⭐️

- Day 1: ⭐️⭐️
- Day 2: ⭐️
- Day 3:
- Day 4:
- Day 5:
- Day 6:
- Day 7:
- Day 8:
- Day 9:
- Day 10:
- Day 11:
- Day 12:

### Past years

<details><summary>2025 — 24/24 ⭐️</summary>

- Day 1: ⭐️⭐️
- Day 2: ⭐️⭐️
- Day 3: ⭐️⭐️
- Day 4: ⭐️⭐️
- Day 5: ⭐️⭐️
- Day 6: ⭐️⭐️
- Day 7: ⭐️⭐️
- Day 8: ⭐️⭐️
- Day 9: ⭐️⭐️
- Day 10: ⭐️⭐️
- Day 11: ⭐️⭐️
- Day 12: ⭐️⭐️

</details>

<details><summary>2024 — 27/50 ⭐️</summary>

- Day 1: ⭐️⭐️
- Day 2: ⭐️⭐️
- Day 3: ⭐️⭐️
- Day 4: ⭐️⭐️
- Day 5: ⭐️⭐️
- Day 6: ⭐️⭐️
- Day 7: ⭐️⭐️
- Day 8: ⭐️⭐️
- Day 9: ⭐️⭐️
- Day 10: ⭐️⭐️
- Day 11: ⭐️⭐️
- Day 12: ⭐️
- Day 13: ⭐️⭐️
- Day 14: ⭐️⭐️
- Day 15:
- Day 16:
- Day 17:
- Day 18:
- Day 19:
- Day 20:
- Day 21:
- Day 22:
- Day 23:
- Day 24:
- Day 25:

</details>

<details><summary>2015 — 12/50 ⭐️</summary>

- Day 1: ⭐️⭐️
- Day 2: ⭐️⭐️
- Day 3: ⭐️⭐️
- Day 4: ⭐️⭐️
- Day 5: ⭐️⭐️
- Day 6: ⭐️⭐️
- Day 7:
- Day 8:
- Day 9:
- Day 10:
- Day 11:
- Day 12:
- Day 13:
- Day 14:
- Day 15:
- Day 16:
- Day 17:
- Day 18:
- Day 19:
- Day 20:
- Day 21:
- Day 22:
- Day 23:
- Day 24:
- Day 25:

</details>
<!-- progress:end -->

## Setup

### Prerequisites
- Python 3.12+
- [UV](https://docs.astral.sh/uv/) (for dependency management)

### Installation

1. Clone the repository:
```bash
git clone https://github.com/ItsMacto/Advent-of-Code-2025.git
cd Advent-of-Code-2025
```

2. Sync dependencies with UV:
```bash
uv sync
```

3. Set up your session cookie (needed for downloading, submitting, and syncing):
   - Get your AOC session cookie:
     1. Go to https://adventofcode.com/ and log in
     2. Open DevTools (`Cmd+Option+I` on Mac, `F12` elsewhere)
     3. Chrome/Edge: **Application** tab > Cookies > `https://adventofcode.com`.
        Firefox/Safari: **Storage** tab > Cookies > `https://adventofcode.com`
     4. Copy the value of the `session` cookie (a long hex string)

   - Create `.aoc_session` file in the project root:
     ```bash
     echo "YOUR_SESSION_COOKIE_HERE" > .aoc_session
     ```

   - Or set environment variable:
     ```bash
     export AOC_SESSION="YOUR_SESSION_COOKIE_HERE"
     ```

   - The cookie expires after about a month, so refresh it at the start of each event.

## Usage

### Create a new day

Create a day for the **current year** :
```bash
uv run main.py create 5
```

Create a day for a **past year**:
```bash
uv run main.py create 5 --year 2024
```

`create` downloads the input automatically if the puzzle is unlocked. If it wasn't (or your cookie had expired), fetch it later with:
```bash
uv run main.py download 5            # current year
uv run main.py download 5 -y 2024    # past year
uv run main.py download 5 --force    # overwrite an existing input.txt
```

Days are validated per year: 2015-2024 have 25 days, 2025 onward has 12.

This creates a folder structure:
```
aoc2026/day5/
├── day5.py      (boilerplate with star1() and star2() functions)
├── input.txt    (will have your downloaded input if session cookie is set)
└── test.txt     (empty, for test data)
```

### Run solutions

Run the **current day** of the **current year** (defaults if no arguments):
```bash
uv run main.py
# or
uv run main.py run
```

Run a **specific day** of the **current year**:
```bash
uv run main.py run 5
```

Run a day from a **past year**:
```bash
uv run main.py run 5 --year 2024
```

### Submit answers

```bash
uv run main.py submit 5              # current year
uv run main.py submit 5 -y 2024      # past year
```

`submit` checks which part you're on, runs that part's `star1()`/`star2()`, asks for confirmation, and posts the answer. A right answer adds the star to the Progress section of this README. It won't submit `0`/`None`, so leftover boilerplate never costs you a wrong-answer timeout.

If you submitted on the website instead, pull your stars into the README with:
```bash
uv run main.py sync                  # current year
uv run main.py sync -y 2015          # past year
```

The current year is always shown at the top of Progress; when a new year starts, the previous one moves into the collapsed "Past years" list automatically. Don't edit between the `progress:start`/`progress:end` markers by hand beyond the star lines.

## Project Structure

```
Advent-of-Code-2025/
├── main.py                 # CLI: create, download, run, submit, sync
├── progress.py             # Renders the README Progress section
├── boilerplate.py          # Template for new days
├── pyproject.toml          # UV/Python configuration
├── .aoc_session            # Session cookie (git-ignored)
├── aoc/
│   └── utils.py            # Helpers shared by every year (input reading, grids, ...)
├── aoc2015/
├── aoc2024/
├── aoc2025/
└── aoc2026/
    ├── day1/
    │   ├── day1.py
    │   ├── input.txt
    │   └── test.txt
    └── ...
```

A new year needs no setup: `create` makes the `aocYYYY/` folder on first use.

## Utilities

The `aoc/utils.py` module provides helpful functions for every year:

### Input Reading
```python
from aoc.utils import read_input

# Read input.txt as list of lines (default)
data = read_input()

# Read without splitting
data = read_input(split=False)

# Read the test.txt file
data = read_input(test=True)

# Read different file
data = read_input("other.txt")
```

#### Other Utils that I use throughout the challenges will be here also like grid handling, etc.

## Solution Template

Each day follows this template:

```python
from aoc.utils import read_input


def star1() -> int:
    data = read_input()
    # Your solution for part 1
    return result


def star2() -> int:
    data = read_input()
    # Your solution for part 2
    return result


if __name__ == "__main__":
    print(f"Star 1: {star1()}")
    print(f"Star 2: {star2()}")
```

When you run a day's solution, you'll see output like:
```
🎄 Running 2026 Day 1:
  ⭐ Star 1: ####
  ⭐ Star 2: ####
```
