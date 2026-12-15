#!/usr/bin/env python3
"""Exact point counts supporting Paper III, by Mohit Tripathi.

For t=2 the model y^2+xy+(2/27)y=x^3 is isomorphic away from
3 to Y^2+3XY+2Y=X^3 via X=9x, Y=27y.
No third-party dependencies or floating-point arithmetic are used.
"""

EXPECTED_TRACES = {7: -1, 13: -4, 19: 2, 31: 5, 37: 2, 181: -16}


def quadratic_character(d, p):
    d %= p
    if d == 0:
        return 0
    r = pow(d, (p - 1) // 2, p)
    if r not in (1, p - 1):
        raise ValueError("Expected an odd prime modulus")
    return -1 if r == p - 1 else 1


def point_count(p, a1, a3):
    """Count y^2+a1*x*y+a3*y=x^3 over F_p, including infinity."""
    counts = {-1: 0, 0: 0, 1: 0}
    for x in range(p):
        d = ((a1 * x + a3)**2 + 4*x**3) % p
        counts[quadratic_character(d, p)] += 1
    points = 1 + sum((1+c)*n for c, n in counts.items())
    return points, counts


def main():
    # Integral model has discriminant -216, so all listed primes are good.
    print("p  #E(F_p)  a_p")
    for p, expected in EXPECTED_TRACES.items():
        points, counts = point_count(p, 3, 2)
        trace = p + 1 - points
        # Independently count solutions directly on the original model.
        a3 = 2 * pow(27, -1, p) % p
        direct = 1 + sum(
            (y*y + x*y + a3*y - x**3) % p == 0
            for x in range(p) for y in range(p)
        )
        if trace != expected or direct != points:
            raise AssertionError(f"Point-count mismatch at p={p}")
        print(f"{p:3d} {points:8d} {trace:4d}")
        if p == 181:
            if counts != {-1: 82, 0: 1, 1: 98} or points != 198:
                raise AssertionError("Discriminant enumeration mismatch at 181")
            # X^2 - a_p X + p modulo 5.
            if ((-trace) % 5, p % 5) != (1, 1):
                raise AssertionError("Unexpected mod-5 Frobenius polynomial")
            if any((z*z + z + 1) % 5 == 0 for z in range(5)):
                raise AssertionError("Expected irreducibility over F_5")
            print(f"    Quadratic character frequencies: {counts}")
            print("    Frobenius polynomial: X^2 + 16X + 181")
            print("    Modulo 5: X^2 + X + 1 (irreducible)")
    print("All 6 exact point-count checks passed.")


if __name__ == "__main__":
    main()
