# SOLMAE-1024 • Algorithm 5 research variant

Source: SOLMAE1024-Type2-Integer.zip. Reference: Kwangjo Kim, [ePrint 2026/817](https://eprint.iacr.org/2026/817), December 14 revision, Table 1 and Algorithm 5, line 5. This is a change to the Python experiment only. No TTA conformance, independent interoperability or security certification is claimed.

## Parameter decisions
* Use the tabulated decimal eta = 1.351, not additional digits recomputed from the smoothing bound. Both Peikert stages use the covariance width as the scalar target. The reference and v4 read smoothing. v5 shares the Q48 covariance constant and shifts it exactly into Q52.
* The previous scalar width was 1.32. Changing this width can change the distribution and signature bytes. Other domain values, including signature width 245.62, are inherited. The verifier is unchanged.
* The signing paths use unscaled rejection, ccs = 1. There is no rho_min parameter or replacement 1.30. This is an implementation decision, not a constant prescribed by the paper. The generic scalar function retains a separate optional legacy scaled mode for regression tests and unrelated helper calls. Historical KAT data include Falcon values. No legacy scaling argument is used by the 1024 Peikert paths.
* For fractional center r in [0,1), half-Gaussian draw k >= 0 and proposal z = -k or k+1, |z-r| >= k. Since eta < 1.8205, x = (z-r)^2/(2 eta^2) - k^2/(2 * 1.8205^2) >= 0. Thus exp(-x) is a valid ideal acceptance probability. Multiplication by a fixed positive scale cancels upon normalization when probabilities are valid. This argument does not bound the numerical error of the finite CDT, polynomial or truncation.
* Python uses wide intermediates. At x = 0 the unscaled polynomial gives 2^64 before subtracting 1. Both paths check that the final threshold fits unsigned 64 bits. Do not port this computation to narrow integers without handling the endpoint.
* Variable-time research software. Changes may affect random-byte consumption and timing. No constant-time, leakage, distributional security or full signature KAT assurance. No recommendation for production deployment.

## Reproduction
Run from this directory without Python optimization. See README.md and validation/. test_eta.py covers the unscaled path. test_samplerz1024.py is a historical scaled-mode regression only. test_solmae1024.py checks all three signers with a shared basis and shared verifier. The single independent-key trial is a smoke test, not a performance study. Only the root test commands are maintained for this variant.
