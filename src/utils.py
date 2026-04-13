"""
Utility functions for RSA cracking operations.
"""

import math


def modinv(a: int, m: int) -> int:
    """
    Compute the modular inverse of a modulo m using the extended Euclidean algorithm.
    Raises ValueError if the inverse does not exist (gcd != 1).
    """
    g, x, _ = _extended_gcd(a % m, m)
    if g != 1:
        raise ValueError(f"Modular inverse does not exist: gcd({a}, {m}) = {g}")
    return x % m


def _extended_gcd(a: int, b: int) -> tuple[int, int, int]:
    """
    Extended Euclidean Algorithm.
    Returns (gcd, x, y) such that a*x + b*y = gcd.
    """
    if a == 0:
        return b, 0, 1
    g, x, y = _extended_gcd(b % a, a)
    return g, y - (b // a) * x, x


def isqrt(n: int) -> int:
    """
    Integer square root of n (floor).
    """
    return math.isqrt(n)


def iroot(n: int, k: int) -> tuple[int, bool]:
    """
    Compute the integer k-th root of n.
    Returns (root, is_exact) where is_exact is True if root^k == n exactly.
    """
    if n < 0:
        raise ValueError("iroot is not defined for negative integers")
    if n == 0:
        return 0, True
    if k == 1:
        return n, True
    if k == 2:
        r = math.isqrt(n)
        return r, r * r == n

    # Newton's method for integer k-th root
    # Initial estimate using float
    r = int(round(n ** (1 / k)))

    # Adjust upward/downward to find the true integer root
    # Clamp to avoid float inaccuracy
    r = max(r - 2, 1)
    while True:
        r1 = ((k - 1) * r + n // (r ** (k - 1))) // k
        if r1 >= r:
            break
        r = r1

    # Verify and fine-tune
    while r ** k > n:
        r -= 1
    while (r + 1) ** k <= n:
        r += 1

    return r, r ** k == n


def compute_private_key(p: int, q: int, e: int) -> int:
    """
    Compute the RSA private key d given p, q, and e.
    d = e^(-1) mod phi(n), where phi(n) = (p-1)(q-1).
    """
    phi = (p - 1) * (q - 1)
    return modinv(e, phi)


def decrypt(c: int, d: int, n: int) -> int:
    """
    RSA decryption: m = c^d mod n.
    """
    return pow(c, d, n)
