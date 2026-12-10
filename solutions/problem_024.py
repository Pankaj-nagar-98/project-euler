"""
Project Euler Problem 24: Lexicographic Permutations

A permutation is an ordered arrangement of objects. For example, 3124 is one
possible permutation of the digits 1, 2, 3 and 4. If all of the permutations are
listed numerically or alphabetically, we call it lexicographic order. The
lexicographic permutations of 0, 1 and 2 are:

    012   021   102   120   201   210

What is the millionth lexicographic permutation of the digits
0, 1, 2, 3, 4, 5, 6, 7, 8 and 9?

URL: https://projecteuler.net/problem=24
"""

from math import factorial
from typing import Sequence

DEFAULT_DIGITS = "0123456789"
DEFAULT_POSITION = 1_000_000


def nth_lexicographic_permutation(
    items: Sequence[str | int] = DEFAULT_DIGITS,
    position: int = DEFAULT_POSITION,
) -> str:
    """
    Return the 1-based `position`-th lexicographic permutation of `items`
    directly using the factorial number system (factoradic) in O(k^2) time.
    """
    remaining = sorted(str(item) for item in items)
    total_perms = factorial(len(remaining))
    if not 1 <= position <= total_perms:
        raise ValueError(f"position must be between 1 and {total_perms}, got {position}")

    idx = position - 1
    result: list[str] = []
    for k in range(len(remaining) - 1, -1, -1):
        block_size = factorial(k)
        choice, idx = divmod(idx, block_size)
        result.append(remaining.pop(choice))

    return "".join(result)


def solve(
    digits: Sequence[str | int] = DEFAULT_DIGITS,
    position: int = DEFAULT_POSITION,
) -> str:
    """Main solver function for Project Euler Problem 24."""
    return nth_lexicographic_permutation(digits, position)


if __name__ == "__main__":
    result = solve()
    print(f"Project Euler Problem 24 Answer: {result}")
