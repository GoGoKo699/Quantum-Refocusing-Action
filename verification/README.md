# Reproducing the finite checks

Use Python 3.10 or later and the standard library from the repository root. Keep Python assertions enabled.

```bash
python3 verification/check.py
```

The program builds the binary table over the eight-element field with reduction polynomial x³+x+1. It checks every product of distinct signs through the stated order at seven sites. Exact fractions verify forward and reverse time splitting for affine drift. It does not compute the higher-degree cuts or verify the general lower bound.

## Example output

```text
k = 2 rows = 8 all Walsh checks passed
k = 3 rows = 16 all Walsh checks passed
k = 4 rows = 64 all Walsh checks passed
k = 5 rows = 128 all Walsh checks passed
k = 6 rows = 512 all Walsh checks passed
k = 7 rows = 1024 all Walsh checks passed
Exact forward-reverse moment splitting verified for affine drift.
```

The [analytical argument](../science/action.md) supports the general statement.

[Code](check.py) · [Model](../science/result.md)
