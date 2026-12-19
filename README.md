# SOLMAE-1024 | ePrint 2026/817 Algorithm 5 research variant

Read RELEASE_NOTES.md for the choice of eta = 1.351 and unscaled rejection. This is an experimental fork.

Python implementations of SOLMAE-1024 using adapted floating-point, Type-2 fixed-point (v4), and full-integer numerical signing (v5).

Research prototype; not production cryptography. Python 3.10+.

## Layout
- `solmae-ref/`: adapted reference SOLMAE modules, parameter scripts and regression tests (no FxP modules).
- `solmae-fxp-integer/`: v4 Type-2 fixed-point modules, helpers, and tests.
- `solmae-full-integer/`: v5 strict integer-path modules, helpers, and tests.
- `benchmark_campaign_v5.py`: v4/v5 paired comparison using the v5 strict algorithm with each version's arithmetic backend.

The benchmark deliberately imports the v5 strict signing/key-derivation modules for both backends to make the backend comparison meaningful. It is **not** a comparison of independent v4 and v5 end-to-end algorithm implementations.

## Signing module mapping

| Version | Module | Function |
|---|---|---|
| FP | `solmae-ref/solmae.py` | `sign` |
| v4 | `solmae-fxp-integer/solmae_fxp.py` | `sign_fxp` |
| v5 | `solmae-full-integer/solmae_fxp_strict.py` | `sign_fxp_strict` |

Strict modules belong only in v5. The v4 prototype retains floating-point helper operations; v5 targets integer-only numerical signing, not all key generation.

## Install
```powershell
py -3.10 -m pip install -r requirements.txt
```

## Run
```powershell
py -3.10 test_eta.py
py -3.10 test_samplerz1024.py
py -3.10 test_solmae1024.py
py -3.10 run_module.py v4
py -3.10 run_module.py v5
py -3.10 test_v5_equivalence.py
py -3.10 benchmark_campaign_v5.py --trials 2 --warmup 1 --out results_full
```

Use `run_module.py` for explicit version selection. The two end-to-end test scripts also include relative reference-path setup.


On Linux or macOS replace py -3.10 with python3. Tested with Python 3.12.16.
Run commands from this directory. The reference key generator uses floating point
for all three paths. The v5 integer claim covers basis conversion and numerical
signing after the integer basis is available.

## Three-way comparison

    py -3.10 compare_three_solmae.py --trials 1 --progress 1 --out results_three
    py -3.10 compare_three_solmae.py --trials 1000 --out results_full/three

Each trial uses independent keys, a common message and a common 40-byte salt.
Randomized signatures can differ. The default message length of 512 bytes is
independent of the lattice dimension. CSV output records trials, pairs and
summary statistics, with environment metadata in JSON. For paired arithmetic
backend campaigns use run_100_and_1000.ps1 or run

    py -3.10 benchmark_campaign_v5.py --trials 100 1000 --out results_full

The paired benchmark uses a deterministic test stream and shared basis. Never
use benchmark randomness in applications.

## Validation

See validation/ for the short test runs. The timings include concurrent work
and are only for smoke testing. No 1000-trial run is reported.
test_solmae1024.py checks constants, FFT round trip, the exact NTRU equation,
and all three signing paths on a shared key with empty, short and 1024-byte
messages. Each signature is checked by the shared verifier. Negative tests cover
message, salt, payload, header, length and empty or zeroed encodings.
The differential tests compare arithmetic primitives. No independent full
signature vectors, distribution proof, side-channel assessment or certification
are claimed. See RELEASE_NOTES.md for parameter and sampler changes.
