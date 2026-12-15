# Hilbert Modularity — Computational Verification

Supplementary computational code for Mohit Tripathi's manuscript *Hilbert Modularity of Rank-2 Finite-Field Hypergeometric Functions with Odd Denominators*.

## Rational CM parameters of the level-three family

The script factors the polynomials P_j(T) = 27(9-8T)^3 - j T^3(1-T) over the rational numbers for all thirteen rational singular moduli, verifies the factorizations by multiplication, determines all rational roots, and excludes T = 0 and T = 1.

| Parameter | CM j-invariant |
| --- | ---: |
| -1/8 | -12288000 |
| 1/2 | 54000 |
| 9/8 | 0 |

The remaining ten rational singular moduli yield no rational roots. All calculations use exact rational arithmetic.

## Elliptic curve point counts at t = 2

[Paper_III_Elliptic_Curve_Point_Counts.py](Paper_III_Elliptic_Curve_Point_Counts.py) verifies the point counts for the elliptic curve y^2 + xy + (2/27)y = x^3 and its integral model Y^2 + 3XY + 2Y = X^3. The script compares quadratic-character enumeration with independent direct counting.

| Prime p | #E(F_p) | Trace a_p |
| ---: | ---: | ---: |
| 7 | 9 | -1 |
| 13 | 18 | -4 |
| 19 | 18 | 2 |
| 31 | 27 | 5 |
| 37 | 36 | 2 |
| 181 | 198 | -16 |

At 181, the quadratic-character frequencies for D(x) = (3x+2)^2 + 4x^3 are 82, 1, 98 for -1, 0, 1 respectively. The Frobenius polynomial X^2 + 16X + 181 reduces to X^2 + X + 1, irreducible over F_5.

Run with Python 3.8 or later (no third-party dependencies):

```sh
python Paper_III_Elliptic_Curve_Point_Counts.py
```

Expected final line: `All 6 exact point-count checks passed.`

These checks concern the stated finite-field enumerations and the Frobenius polynomial, not a verification of all hypotheses of the modularity argument.

## Reproduce the CM calculations

```sh
python -m pip install -r requirements.txt
python Paper_III_Rational_CM_Parameters.py
```

Expected final line: `All 13 exact rational CM checks passed.`

Tested with SymPy 1.14.0. This supplementary computation supports the explicit CM exclusion in the manuscript's large-image argument; it is not a formal verification of the entire manuscript or a claim of nonautomorphy at the CM parameters.
