"""
Project Euler Problem 26: Reciprocal Cycles

A unit fraction contains 1 in the numerator. The decimal representation of the
unit fractions with denominators 2 to 10 are given:

    1/2  = 0.5
    1/3  = 0.(3)
    1/4  = 0.25
    1/5  = 0.2
    1/6  = 0.1(6)
    1/7  = 0.(142857)
    1/8  = 0.125
    1/9  = 0.(1)
    1/10 = 0.1

Where 0.1(6) means 0.166666..., and has a 1-digit recurring cycle. It can be
seen that 1/7 has a 6-digit recurring cycle.

Find the value of d < 1000 for which 1/d contains the longest recurring cycle
in its decimal fraction part.

URL: https://projecteuler.net/problem=26
"""


def recurring_cycle_length(d: int) -> int:
    """
    Return the length of the recurring decimal cycle of 1/d.

    Factors of 2 and 5 only contribute to the non-repeating prefix. Once removed,
    the remaining denominator d' satisfies gcd(10, d') = 1, and the cycle length
    is the multiplicative order of 10 modulo d' (smallest k >= 1 with 10^k ≡ 1 mod d').
    """
    if d <= 1:
        return 0

    reduced = d
    while reduced % 2 == 0:
        reduced //= 2
    while reduced % 5 == 0:
        reduced //= 5

    if reduced == 1:
        return 0

    length = 1
    remainder = 10 % reduced
    while remainder != 1:
        remainder = (remainder * 10) % reduced
        length += 1
    return length


def longest_reciprocal_cycle_denominator(limit: int = 1000) -> int:
    """
    Return d < limit for which 1/d has the longest recurring decimal cycle.

    Searches downward from limit - 1 and terminates early once d - 1 <= max_length,
    because the maximum possible cycle length for denominator d is d - 1.
    """
    if limit <= 2:
        raise ValueError(f"limit must be greater than 2, got {limit}")

    best_d = 0
    max_length = -1

    for d in range(limit - 1, 1, -1):
        if d - 1 <= max_length:
            break
        length = recurring_cycle_length(d)
        if length > max_length:
            max_length = length
            best_d = d

    return best_d


def solve(limit: int = 1000) -> int:
    """Main solver function for Project Euler Problem 26."""
    return longest_reciprocal_cycle_denominator(limit)


if __name__ == "__main__":
    result = solve()
    print(f"Project Euler Problem 26 Answer: {result}")
