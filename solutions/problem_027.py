"""
Project Euler Problem 27: Quadratic Primes

Euler discovered the remarkable quadratic formula:
    n^2 + n + 41

It turns out that the formula will produce 40 primes for the consecutive
integer values 0 <= n <= 39. However, when n = 40, 40^2 + 40 + 41 = 40(40 + 1) + 41
is divisible by 41, and certainly when n = 41, 41^2 + 41 + 41 is clearly
divisible by 41.

The incredible formula n^2 - 79n + 1601 was discovered, which produces 80 primes
for the consecutive values 0 <= n <= 79. The product of the coefficients,
-79 and 1601, is -126479.

Considering quadratics of the form:
    n^2 + an + b, where |a| < 1000 and |b| <= 1000
where |n| is the modulus/absolute value of n (e.g. |11| = 11 and |-4| = 4).

Find the product of the coefficients, a and b, for the quadratic expression
that produces the maximum number of primes for consecutive values of n,
starting with n = 0.

URL: https://projecteuler.net/problem=27
"""

from utils.primes import is_prime, sieve_primes


def consecutive_prime_count(
    a: int,
    b: int,
    prime_set: set[int] | None = None,
    sieve_limit: int = 0,
) -> int:
    """
    Count consecutive non-negative integers n = 0, 1, 2, ... for which
    n^2 + a*n + b is prime.
    """
    n = 0
    while True:
        val = n * n + a * n + b
        if val <= 1:
            return n
        if prime_set is not None and val < sieve_limit:
            if val not in prime_set:
                return n
        elif not is_prime(val):
            return n
        n += 1


def max_quadratic_primes_product(max_a: int = 1000, max_b: int = 1000) -> int:
    """
    Find the product a * b for |a| < max_a and |b| <= max_b maximizing the
    number of consecutive primes produced by n^2 + a*n + b starting at n = 0.

    Optimizations:
    - At n = 0, n^2 + a*n + b = b, so b must be a positive prime <= max_b.
    - At n = 1, 1 + a + b = p must also be prime, so a = p - 1 - b for primes p
      with |p - 1 - b| < max_a.
    """
    if max_a <= 0 or max_b < 2:
        raise ValueError(f"Expected max_a > 0 and max_b >= 2, got ({max_a}, {max_b})")

    sieve_limit = max(20000, 2 * max_a + max_b + 10)
    primes = sieve_primes(sieve_limit)
    prime_set = set(primes)

    b_candidates = [p for p in primes if p <= max_b]
    best_count = 1
    best_product = 0  # (a=0, b=b_candidates[0]) gives at least n=0 prime

    for b in b_candidates:
        min_p = b + 2 - max_a
        max_p = b + max_a
        for p in primes:
            if p < min_p:
                continue
            if p > max_p:
                break
            a = p - 1 - b
            count = consecutive_prime_count(a, b, prime_set, sieve_limit)
            if count > best_count:
                best_count = count
                best_product = a * b

    return best_product


def solve(max_a: int = 1000, max_b: int = 1000) -> int:
    """Main solver function for Project Euler Problem 27."""
    return max_quadratic_primes_product(max_a, max_b)


if __name__ == "__main__":
    result = solve()
    print(f"Project Euler Problem 27 Answer: {result}")
