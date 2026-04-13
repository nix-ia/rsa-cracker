"""
Small exponent RSA attack.

When e is small (e.g. e=3) and the message m is small enough that
m^e < n, the ciphertext c = m^e without any modular reduction.
In that case, c^(1/e) directly gives back m.
"""

from src.utils import iroot
from typing import Optional


def small_exponent_attack(c: int, e: int, verbose: bool = False) -> Optional[int]:
    """
    Attempt to recover plaintext m from ciphertext c when e is small.

    This works when: m^e < n  (i.e. no modular reduction occurred).
    In that case: c = m^e  =>  m = c^(1/e)

    Returns m if the e-th root of c is an exact integer, None otherwise.
    """
    if verbose:
        print(f"  [small_e] Attempting integer {e}-th root of c={c}")

    root, is_exact = iroot(c, e)

    if is_exact:
        if verbose:
            print(f"  [small_e] Exact root found: m={root}")
        return root

    if verbose:
        print(f"  [small_e] No exact integer root found (c is not a perfect {e}-th power)")
    return None
