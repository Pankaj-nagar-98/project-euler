"""
Project Euler Problem 22: Names Scores

Using names.txt, a 46K text file containing over five-thousand first names,
begin by sorting it into alphabetical order. Then working out the alphabetical
value for each name, multiply this value by its alphabetical position in the
list to obtain a name score.

For example, when the list is sorted into alphabetical order, COLIN, which is
worth 3 + 15 + 12 + 9 + 14 = 53, is the 938th name in the list. So, COLIN
would obtain a score of 938 * 53 = 49714.

What is the total of all the name scores in the file?

URL: https://projecteuler.net/problem=22
"""

import json
from pathlib import Path

DEFAULT_DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "p022_names.txt"


def alphabetical_value(name: str) -> int:
    """Return the 1-indexed alphabetical sum of letters in a name (A=1..Z=26)."""
    offset = ord("A") - 1
    return sum(ord(ch) - offset for ch in name.strip().upper() if "A" <= ch <= "Z")


def load_names(file_path: Path | str = DEFAULT_DATA_PATH) -> list[str]:
    """Load quoted, comma-separated names from the Project Euler names dataset."""
    raw = Path(file_path).read_text(encoding="utf-8-sig").strip()
    if not raw:
        return []
    return json.loads(f"[{raw}]")


def total_name_scores(names: list[str]) -> int:
    """Sort names alphabetically and compute the sum of (position * alphabetical value)."""
    sorted_names = sorted(names)
    return sum(
        idx * alphabetical_value(name)
        for idx, name in enumerate(sorted_names, start=1)
    )


def solve(file_path: Path | str = DEFAULT_DATA_PATH) -> int:
    """Main solver function for Project Euler Problem 22."""
    names = load_names(file_path)
    return total_name_scores(names)


if __name__ == "__main__":
    result = solve()
    print(f"Project Euler Problem 22 Answer: {result}")
