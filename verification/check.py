"""The program builds the binary table over the eight-element field with reduction polynomial x³+x+1. Run from the repository root."""
from itertools import combinations
from fractions import Fraction as F

def mul(a, b):
    result = 0
    for j in range(3):
        if b & 1:
            result ^= a
        b >>= 1
        a <<= 1
        if a & 8:
            a ^= 11
    return result

def power(a, n):
    x = 1
    for i in range(n):
        x = mul(x, a)
    return x
for k in (2, 3, 4, 5, 6, 7):
    col = [sum((power(a, 2 * j + 1) << 3 * j for j in range(k // 2))) + (k % 2 << 3 * (k // 2)) for a in range(1, 8)]
    n = 1 << (3 * (k // 2) + k % 2)
    for w in range(1, k + 1):
        for subset in combinations(col, w):
            mask = 0
            for x in subset:
                mask ^= x
            assert mask != 0
            assert sum(((-1) ** (y & mask).bit_count() for y in range(n))) == 0
    print('k =', k, 'rows =', n, 'all Walsh checks passed')

    def moment(i, l):
        return F((i + 1) ** (l + 1) - i ** (l + 1), (l + 1) * (2 * n) ** (l + 1))
    for l in (0, 1):
        assert all((moment(i, l) + moment(2 * n - 1 - i, l) == F(1, n * (l + 1)) for i in range(n)))
print('Exact forward-reverse moment splitting verified for affine drift.')
