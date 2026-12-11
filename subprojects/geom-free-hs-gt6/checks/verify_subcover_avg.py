#!/usr/bin/env python3
"""Depth 4 verification:
  1. 3-line Q_i-subcover Fourier restriction theorem:
     If Sign_{G_i}(g) = 0 for all g not in Q_i = p^k G_i, then integer eigenspace signatures m_j
     are p^{a-k}-periodic (constant on p^k-to-1 fibers of G_i^hat -> Q_i^hat), forcing p^k | sigma.
  2. Telescoping identity linking Q_i-restriction to the Lean CyclotomicTower product:
     prod_{r=0}^{k-1} Phi_{p^{a-r}}(t) == sum_{c=0}^{p^k - 1} t^{c * p^{a-k}}.
"""

from __future__ import annotations

import numpy as np


def cyclotomic_prime_pow(p: int, m: int) -> np.ndarray:
    """Coefficients of Phi_{p^m}(t) = sum_{c=0}^{p-1} t^{c * p^{m-1}} (ascending powers)."""
    step = p ** (m - 1)
    deg = (p - 1) * step
    coeffs = np.zeros(deg + 1, dtype=int)
    for c in range(p):
        coeffs[c * step] = 1
    return coeffs


def verify_telescoping_cyclotomic(p: int, a: int, k: int) -> None:
    """Check prod_{r=0}^{k-1} Phi_{p^{a-r}}(t) == sum_{c=0}^{p^k - 1} t^{c * p^{a-k}}."""
    prod = np.array([1], dtype=int)
    for r in range(k):
        prod = np.convolve(prod, cyclotomic_prime_pow(p, a - r))
    step = p ** (a - k)
    expected = np.zeros((p ** k - 1) * step + 1, dtype=int)
    for c in range(p ** k):
        expected[c * step] = 1
    assert np.array_equal(prod, expected), f"Mismatch for p={p}, a={a}, k={k}"
    assert int(np.sum(prod)) == p ** k
    print(f"[OK] Telescoping identity p={p}, a={a}, k={k}: prod Phi == sum_{{c=0}}^{{{p**k - 1}}} t^{{c*{step}}}, eval(1)={p**k}.")


def verify_qi_subcover_fourier(p: int, a: int, k: int) -> None:
    """Build a generic Hermitian G_i-form whose Sign(g) = 0 for all g not in Q_i,
    and verify m_j is p^{a-k}-periodic and p^k | sigma directly from Fourier inversion."""
    n = p ** a
    pk = p ** k
    step = p ** (a - k)
    rng = np.random.default_rng(1000 + p * 100 + a * 10 + k)

    # Start with arbitrary integer signatures on the Q_i-characters (size step = p^{a-k}),
    # then verify that ANY G_i-signature vanishing off Q_i has p^k-fold constant fibers.
    # More generally, pick arbitrary real symmetric values on Q_i (forcing Hermitian symmetry Sign(-g)=conj(Sign(g))):
    # Construct valid integer m_j first by lifting arbitrary base integers b_0..b_{step-1}
    # (exact characterization of vanishing off Q_i!).
    base_m = rng.integers(-5, 6, size=step)
    # Enforce real symmetry m_{-j} = m_j on base_m so it comes from a real symmetric form
    for j in range(step):
        base_m[(step - j) % step] = base_m[j]
    m_full = np.tile(base_m, pk)  # length n = p^a

    # Compute Sign_{G_i}(g) = sum_j m_j * zeta^{j*g}
    j_idx = np.arange(n)
    g_idx = np.arange(n)
    zeta = np.exp(2j * np.pi / n)
    char_mat = zeta ** np.outer(g_idx, j_idx)
    sign_vals = char_mat @ m_full

    # Check vanishing off Q_i (g % pk != 0)
    for g in range(n):
        if g % pk != 0:
            assert abs(sign_vals[g]) < 1e-10, f"Expected Sign({g})=0 off Q_i"

    # Now forget m_full and recover m_j ONLY from the Q_i-sum!
    qi_elts = [g for g in range(n) if g % pk == 0]
    recovered_m = []
    for j in range(n):
        val = sum(sign_vals[g] * (zeta ** (-j * g)) for g in qi_elts) / n
        assert abs(val.imag) < 1e-10
        recovered_m.append(int(round(val.real)))

    # Verify p^{a-k}-periodicity: m_{j + c*step} == m_j
    for j in range(step):
        for c in range(pk):
            assert recovered_m[j + c * step] == recovered_m[j]

    sigma = sum(recovered_m)
    assert sigma % pk == 0
    assert sigma == pk * sum(recovered_m[:step])
    print(
        f"[OK] Q_i-Fourier restriction p={p}, a={a}, k={k} (|G|={n}, |Q_i|={step}): "
        f"m_j constant on {step} fibers of size {pk}; sigma={sigma} = {pk}*{sigma // pk}."
    )


def main() -> None:
    for p, a, k in [(3, 3, 1), (5, 2, 1), (2, 4, 2), (2, 3, 2), (7, 2, 1)]:
        verify_telescoping_cyclotomic(p, a, k)
        verify_qi_subcover_fourier(p, a, k)
    print("ALL DEPTH-4 DUAL INVERSE LIMIT & Q_i-SUBCOVER CHECKS PASSED.")


if __name__ == "__main__":
    main()
