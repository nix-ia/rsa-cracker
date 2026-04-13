"""
Pollard's Rho factorization attack.

Probabilistic algorithm using Floyd's cycle detection.
More efficient than trial division for medium-sized n.
"""

import math
import random
from typing import Optional


def pollard_rho(n: int, verbose: bool = False) -> Optional[tuple[int, int]]:
    """
    Pollard's Rho algorithm to factor n.

    Uses Floyd's cycle detection with f(x) = (x^2 + c) mod n.
    Tries multiple random seeds if the first attempt fails.

    Returns (p, q) if a non-trivial factor is found, None otherwise.
    """
    if n % 2 == 0:
        return 2, n // 2

    for attempt in range(20):
        c = random.randint(1, n - 1)
        result = _rho_cycle(n, c, verbose)
        if result is not None:
            p = result
            q = n // p
            if verbose:
                print(f"  [pollard] Factor found on attempt {attempt + 1}: p={p}")
            return (p, q) if p < q else (q, p)

    if verbose:
        print("  [pollard] No factor found after 20 attempts")
    return None


def _rho_cycle(n: int, c: int, verbose: bool) -> Optional[int]:
    """
    Single Pollard's Rho iteration using Floyd's cycle detection.
    Returns a non-trivial factor of n, or None.
    """
    f = lambda x: (x * x + c) % n

    x = random.randint(2, n - 1)
    y = x
    d = 1

    while d == 1:
        x = f(x)          # tortoise: one step
        y = f(f(y))       # hare: two steps
        d = math.gcd(abs(x - y), n)

    if d != n:
        return d
    return None
