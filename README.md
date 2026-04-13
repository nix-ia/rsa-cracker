# rsa-cracker

A Python CLI tool that demonstrates classical RSA attacks when cryptographic parameters are weak.

> **Educational purpose only.** This tool illustrates why proper RSA parameters (large primes, padding, etc.) are critical.

---

## Attacks implemented

| Attack | Method | Best against |
|---|---|---|
| `small_e` | Integer e-th root | Small `e` (e.g. 3) with unpadded small message |
| `trial` | Trial division up to √n | Small `n` (< ~10¹²) |
| `fermat` | Fermat's factorization | `n` where `p` and `q` are close |
| `pollard` | Pollard's Rho (Floyd cycle) | Medium `n` with no small factors |

---

## Requirements

- Python **3.10+**
- No external dependencies

---

## Usage

```bash
# Auto mode — tries all attacks in order
python main.py --n 3233 --e 17 --c 855

# Force a specific attack
python main.py --n 3233 --e 17 --c 855 --attack trial

# Small exponent attack (e=3, m^e < n)
python main.py --n 3233 --e 3 --c 27 --attack small_e

# Verbose output
python main.py --n 3233 --e 17 --c 855 --verbose
```

### Arguments

| Argument | Description |
|---|---|
| `--n` | RSA modulus |
| `--e` | Public exponent |
| `--c` | Ciphertext (as integer) |
| `--attack` | `auto` (default), `trial`, `fermat`, `pollard`, `small_e` |
| `--verbose` / `-v` | Show detailed progress |

---

## Example output

```
==================================================
  RSA Cracker
==================================================
  n = 3233
  e = 17
  c = 855
  attack = auto
==================================================

[+] Attack succeeded: trial
────────────────────────────────────────
  p          = 53
  q          = 61
  d (priv)   = 2753
  plaintext  = 65
────────────────────────────────────────
```

---

## Project structure

```
rsa-cracker/
├── main.py                      # CLI entry point
├── requirements.txt
├── .gitignore
├── README.md
└── src/
    ├── utils.py                 # modinv, iroot, decrypt helpers
    ├── cracker.py               # RSACracker orchestrator
    └── attacks/
        ├── factorization.py     # Trial division + Fermat
        ├── pollard_rho.py       # Pollard's Rho
        └── small_e.py           # Small exponent / cube root attack
```
