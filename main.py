"""
RSA Cracker — CLI entry point.

Usage:
  python main.py --n 3233 --e 17 --c 855
  python main.py --n 3233 --e 3 --c 27
  python main.py --n 3233 --e 17 --c 855 --attack trial --verbose
"""

import argparse
import sys

from src.cracker import RSACracker, ATTACKS


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="rsa-cracker",
        description="Crack weak RSA keys using classical cryptanalysis attacks.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py --n 3233 --e 17 --c 855
  python main.py --n 3233 --e 3  --c 27   --attack small_e
  python main.py --n 3233 --e 17 --c 855  --attack trial --verbose
        """,
    )
    parser.add_argument("--n", type=int, required=True, help="RSA modulus (public key)")
    parser.add_argument("--e", type=int, required=True, help="Public exponent")
    parser.add_argument("--c", type=int, required=True, help="Ciphertext as integer")
    parser.add_argument(
        "--attack",
        choices=["auto"] + ATTACKS,
        default="auto",
        help="Attack to use (default: auto — tries all in order)",
    )
    parser.add_argument(
        "--verbose", "-v",
        action="store_true",
        help="Show detailed progress for each attack",
    )
    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    print(f"\n{'='*50}")
    print(f"  RSA Cracker")
    print(f"{'='*50}")
    print(f"  n = {args.n}")
    print(f"  e = {args.e}")
    print(f"  c = {args.c}")
    print(f"  attack = {args.attack}")
    print(f"{'='*50}\n")

    cracker = RSACracker(n=args.n, e=args.e, c=args.c, verbose=args.verbose)

    try:
        result = cracker.crack(attack=args.attack)
    except ValueError as err:
        print(f"[-] Crack failed: {err}")
        sys.exit(1)

    print(f"\n[+] Attack succeeded: {result.attack_used}")
    print(f"{'─'*40}")
    if result.p is not None:
        print(f"  p          = {result.p}")
        print(f"  q          = {result.q}")
        print(f"  d (priv)   = {result.d}")
    print(f"  plaintext  = {result.plaintext}")
    print(f"{'─'*40}\n")


if __name__ == "__main__":
    main()
