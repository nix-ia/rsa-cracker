"""
RSACracker — orchestrates all available attacks against a weak RSA key.

Attack order (auto mode):
  1. Small exponent attack  — instant if e is small and m^e < n
  2. Trial division         — reliable for small n
  3. Fermat's factorization — efficient when p ≈ q
  4. Pollard's Rho          — probabilistic, good for medium n
"""

from dataclasses import dataclass
from typing import Optional

from src.attacks.factorization import trial_division, fermat_factorization
from src.attacks.pollard_rho import pollard_rho
from src.attacks.small_e import small_exponent_attack
from src.utils import compute_private_key, decrypt


ATTACKS = ["small_e", "trial", "fermat", "pollard"]


@dataclass
class CrackResult:
    attack_used: str
    p: Optional[int] = None
    q: Optional[int] = None
    d: Optional[int] = None
    plaintext: Optional[int] = None


class RSACracker:
    def __init__(self, n: int, e: int, c: int, verbose: bool = False):
        """
        Initialize the RSA cracker with a public key and ciphertext.

        Args:
            n: RSA modulus
            e: Public exponent
            c: Ciphertext (integer)
            verbose: Print progress details
        """
        self.n = n
        self.e = e
        self.c = c
        self.verbose = verbose

    def crack(self, attack: str = "auto") -> CrackResult:
        """
        Attempt to crack the RSA ciphertext.

        Args:
            attack: One of 'auto', 'trial', 'fermat', 'pollard', 'small_e'

        Returns:
            CrackResult with recovered values.

        Raises:
            ValueError: If the attack fails or the name is unknown.
        """
        if attack not in ["auto"] + ATTACKS:
            raise ValueError(f"Unknown attack '{attack}'. Choose from: auto, {', '.join(ATTACKS)}")

        attacks_to_try = ATTACKS if attack == "auto" else [attack]

        for name in attacks_to_try:
            if self.verbose:
                print(f"\n[*] Trying attack: {name}")

            result = self._run_attack(name)
            if result is not None:
                return result

        raise ValueError(
            f"All attacks failed for n={self.n}, e={self.e}. "
            "The modulus may be too large for these methods."
        )

    def _run_attack(self, name: str) -> Optional[CrackResult]:
        """Run a single named attack and return a CrackResult or None."""

        # --- Small exponent attack ---
        if name == "small_e":
            m = small_exponent_attack(self.c, self.e, verbose=self.verbose)
            if m is not None:
                return CrackResult(attack_used="small_e", plaintext=m)
            return None

        # --- Factorization-based attacks ---
        factors = None
        if name == "trial":
            factors = trial_division(self.n, verbose=self.verbose)
        elif name == "fermat":
            factors = fermat_factorization(self.n, verbose=self.verbose)
        elif name == "pollard":
            factors = pollard_rho(self.n, verbose=self.verbose)

        if factors is None:
            return None

        p, q = factors
        try:
            d = compute_private_key(p, q, self.e)
            m = decrypt(self.c, d, self.n)
        except ValueError as err:
            if self.verbose:
                print(f"  [!] Key recovery failed: {err}")
            return None

        return CrackResult(attack_used=name, p=p, q=q, d=d, plaintext=m)
