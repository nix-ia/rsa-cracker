"""
Factorization-based RSA attacks.

- Trial division: brute-force factor search up to sqrt(n)
- Fermat's factorization: efficient when p and q are close to each other
"""

import math
from typing import Optional


def trial_division(n: int, verbose: bool = False) -> Optional[tuple[int, int]]:
    """
    Factor n by trial division: try every integer from 2 to sqrt(n).

    Efficient for small n or when n has a small prime factor.

    Returns (p, q) if factorization is found, None otherwise.
    """
    if n % 2 == 0:
        return 2, n // 2

    limit = math.isqrt(n) + 1
    if verbose:
        print(f"  [trial] Checking divisors up to {limit}...")

    i = 3
    while i <= limit:
        if n % i == 0:
            if verbose:
                print(f"  [trial] Found factor: {i}")
            return i, n // i
        i += 2

    return None


def fermat_factorization(n: int, max_iter: int = 1_000_000, verbose: bool = False) -> Optional[tuple[int, int]]:
    """
    Fermat's factorization method.

    Represents n = a^2 - b^2 = (a+b)(a-b), starting from a = ceil(sqrt(n)).
    Very efficient when p and q are close to each other (|p - q| is small).

    Returns (p, q) if factorization is found within max_iter, None otherwise.
    """
    a = math.isqrt(n)
    if a * a < n:
        a += 1  # ceil(sqrt(n))

    if verbose:
        print(f"  [fermat] Starting from a = {a}, max iterations = {max_iter}")

    for i in range(max_iter):
        b2 = a * a - n
        b = math.isqrt(b2)
        if b * b == b2:
            p = a - b
            q = a + b
            if p > 1 and q > 1:
                if verbose:
                    print(f"  [fermat] Found after {i + 1} iterations: a={a}, b={b}")
                return p, q
        a += 1

    if verbose:
        print(f"  [fermat] No factor found within {max_iter} iterations")
    return None
