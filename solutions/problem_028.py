"""
Project Euler Problem 28: Number Spiral Diagonals

Starting with the number 1 and moving to the right in a clockwise direction
a 5 by 5 spiral is formed as follows:

    21 22 23 24 25
    20  7  8  9 10
    19  6  1  2 11
    18  5  4  3 12
    17 16 15 14 13

It can be verified that the sum of the numbers on the diagonals is 101.

What is the sum of the numbers on the diagonals in a 1001 by 1001 spiral
formed in the same way?

URL: https://projecteuler.net/problem=28
"""


def spiral_diagonal_sum(size: int = 1001) -> int:
    """
    Return the sum of the diagonal elements in a `size x size` clockwise
    number spiral using an O(1) closed-form polynomial.

    For odd side length size = 2m + 1, layer k (1 <= k <= m) has corners:
        (2k + 1)^2, (2k + 1)^2 - 2k, (2k + 1)^2 - 4k, (2k + 1)^2 - 6k
    whose sum is 16k^2 + 4k + 4. Summing k = 1..m plus the center 1 yields:
        1 + 2m(8m^2 + 15m + 13) / 3
    """
    if size < 1 or size % 2 == 0:
        raise ValueError(f"size must be a positive odd integer, got {size}")

    m = (size - 1) // 2
    return 1 + (2 * m * (8 * m * m + 15 * m + 13)) // 3


def solve(size: int = 1001) -> int:
    """Main solver function for Project Euler Problem 28."""
    return spiral_diagonal_sum(size)


if __name__ == "__main__":
    result = solve()
    print(f"Project Euler Problem 28 Answer: {result}")
