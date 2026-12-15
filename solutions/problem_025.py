"""
Project Euler Problem 25: 1000-digit Fibonacci Number

The Fibonacci sequence is defined by the recurrence relation:
    F_n = F_{n-1} + F_{n-2}, where F_1 = 1 and F_2 = 1.

Hence the first 12 terms will be:
    F_1 = 1, F_2 = 1, F_3 = 2, F_4 = 3, F_5 = 5, F_6 = 8,
    F_7 = 13, F_8 = 21, F_9 = 34, F_10 = 55, F_11 = 89, F_12 = 144

The 12th term, F_12, is the first term to contain three digits.

What is the index of the first term in the Fibonacci sequence to contain 1000 digits?

URL: https://projecteuler.net/problem=25
"""


def first_fibonacci_with_digits(digits: int = 1000) -> int:
    """
    Return the 1-based index of the first Fibonacci term containing at least
    `digits` decimal digits using exact arbitrary-precision integer iteration.
    """
    if digits < 1:
        raise ValueError(f"digits must be at least 1, got {digits}")
    if digits == 1:
        return 1

    threshold = 10 ** (digits - 1)
    a, b = 1, 1
    index = 2
    while b < threshold:
        a, b = b, a + b
        index += 1
    return index


def solve(digits: int = 1000) -> int:
    """Main solver function for Project Euler Problem 25."""
    return first_fibonacci_with_digits(digits)


if __name__ == "__main__":
    result = solve()
    print(f"Project Euler Problem 25 Answer: {result}")
