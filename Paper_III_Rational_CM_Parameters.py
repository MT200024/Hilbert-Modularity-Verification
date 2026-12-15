#!/usr/bin/env python3
"""Exact rational CM parameter checks for Paper III (Mohit Tripathi).

Hilbert Modularity of Rank-2 Finite-Field Hypergeometric Functions
with Odd Denominators.

For j(E_3(t)) = 27(9-8t)^3 / (t^3(1-t)), factor the polynomial
P_j(T) = 27(9-8T)^3 - j*T^3*(1-T) over Q for each of the thirteen
rational singular moduli. Check all rational roots and verify the
claimed nonsingular CM parameter list. No floating-point arithmetic.

Requires SymPy. Run: python Paper_III_Rational_CM_Parameters.py
"""
from sympy import Poly, QQ, Rational, symbols

T = symbols("T")
J = (
    0, 1728, -3375, 8000, -32768, 54000, 287496, -884736,
    -12288000, 16581375, -884736000, -147197952000,
    -262537412640768000,
)
EXPECTED = {
    0: {Rational(9, 8)},
    54000: {Rational(1, 2)},
    -12288000: {Rational(-1, 8)},
}


def main():
    all_parameters = {}
    for j in J:
        P = Poly(27 * (9 - 8*T)**3 - j*T**3 * (1 - T), T, domain=QQ)
        scalar, factors = P.factor_list()
        reconstructed = Poly(scalar, T, domain=QQ)
        for factor, multiplicity in factors:
            reconstructed *= factor**multiplicity
        if reconstructed != P:
            raise AssertionError(f"Factorization mismatch for j={j}")
        roots = set(P.ground_roots())
        if roots != EXPECTED.get(j, set()):
            raise AssertionError(f"Unexpected rational roots for j={j}: {roots}")
        if P.eval(0) == 0 or P.eval(1) == 0:
            raise AssertionError(f"Singular parameter is a root for j={j}")
        for t in roots:
            if P.eval(t) != 0 or 27*(9-8*t)**3/(t**3*(1-t)) != j:
                raise AssertionError(f"Incorrect j-invariant at t={t}")
            all_parameters[t] = j
        print(f"j = {j}")
        print(f"  Factorization: {scalar} * " + " * ".join(
            f"({factor.as_expr()})**{multiplicity}" for factor, multiplicity in factors))
        print(f"  Rational roots: {sorted(roots)}")
    if all_parameters != {t: j for j, roots in EXPECTED.items() for t in roots}:
        raise AssertionError("CM parameter list mismatch")
    print("\nNonsingular rational CM parameters (t, j):")
    for t, j in sorted(all_parameters.items()):
        print(f"  {t}: {j}")
    print(f"\nAll {len(J)} exact rational CM checks passed.")


if __name__ == "__main__":
    main()
