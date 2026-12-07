"""
Project Euler Problem 23: Non-Abundant Sums

A perfect number is a number for which the sum of its proper divisors is
exactly equal to the number. For example, the sum of the proper divisors of 28
would be 1 + 2 + 4 + 7 + 14 = 28, which means that 28 is a perfect number.

A number n is called deficient if the sum of its proper divisors is less than n
and it is called abundant if this sum exceeds n.

As 12 is the smallest abundant number, 1 + 2 + 3 + 4 + 6 = 16, the smallest
number that can be written as the sum of two abundant numbers is 24. By
mathematical analysis, it can be shown that all integers greater than 28123 can
be written as the sum of two abundant numbers. However, this upper limit cannot
be reduced any further by analysis even though it is known that the greatest
number that cannot be expressed as the sum of two abundant numbers is less than
this limit.

Find the sum of all the positive integers which cannot be written as the sum of
two abundant numbers.

URL: https://projecteuler.net/problem=23
"""

DEFAULT_LIMIT = 28123


def proper_divisor_sums(limit: int) -> list[int]:
    """Return a list d where d[n] is the sum of proper divisors of n for 0 <= n <= limit."""
    if limit < 0:
        return []
    sums = [0] * (limit + 1)
    for i in range(1, limit // 2 + 1):
        for multiple in range(2 * i, limit + 1, i):
            sums[multiple] += i
    return sums


def abundant_numbers(limit: int) -> list[int]:
    """Return all abundant numbers up to and including limit in ascending order."""
    if limit < 12:
        return []
    sums = proper_divisor_sums(limit)
    return [n for n in range(12, limit + 1) if sums[n] > n]


def sum_non_abundant_sums(limit: int = DEFAULT_LIMIT) -> int:
    """
    Compute the sum of all positive integers <= limit that cannot be expressed
    as the sum of two abundant numbers.
    """
    if limit <= 0:
        return 0

    abundants = abundant_numbers(limit)
    abundant_set = set(abundants)
    even_abundant_set = {a for a in abundants if a % 2 == 0}
    odd_abundants = [a for a in abundants if a % 2 == 1]

    total = 0
    for n in range(1, limit + 1):
        is_abundant_sum = False
        if n % 2 == 1:
            # An odd sum must be an odd abundant number plus an even abundant number.
            for a in odd_abundants:
                if a >= n:
                    break
                if (n - a) in even_abundant_set:
                    is_abundant_sum = True
                    break
        else:
            half = n // 2
            for a in abundants:
                if a > half:
                    break
                if (n - a) in abundant_set:
                    is_abundant_sum = True
                    break
        if not is_abundant_sum:
            total += n

    return total


def solve(limit: int = DEFAULT_LIMIT) -> int:
    """Main solver function for Project Euler Problem 23."""
    return sum_non_abundant_sums(limit)


if __name__ == "__main__":
    result = solve()
    print(f"Project Euler Problem 23 Answer: {result}")
