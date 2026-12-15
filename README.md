# Hilbert Modularity — Paper III Computational Verification

Supplementary computational code for Mohit Tripathi's manuscript *Hilbert Modularity of Rank-2 Finite-Field Hypergeometric Functions with Odd Denominators*.

## Rational CM parameters of the level-three family

The script factors the polynomials P_j(T) = 27(9-8T)^3 - j T^3(1-T) over the rational numbers for all thirteen rational singular moduli, verifies the factorizations by multiplication, determines all rational roots, and excludes T = 0 and T = 1.

| Parameter | CM j-invariant |
| --- | ---: |
| -1/8 | -12288000 |
| 1/2 | 54000 |
| 9/8 | 0 |

The remaining ten rational singular moduli yield no rational roots. All calculations use exact rational arithmetic.

## Reproduce the calculations

```sh
python -m pip install -r requirements.txt
python Paper_III_Rational_CM_Parameters.py
```

Expected final line: `All 13 exact rational CM checks passed.`

Tested with SymPy 1.14.0. This supplementary computation supports the explicit CM exclusion in the manuscript's large-image argument; it is not a formal verification of the entire manuscript or a claim of nonautomorphy at the CM parameters.
