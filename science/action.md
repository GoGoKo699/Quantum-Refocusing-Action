# Moment orthogonality and a matching sign schedule

## Moment conditions for general controls

Let U(t) denote the control-only path and W_S(t)=U(t)† Z_S U(t). First-order variation in the drift coefficient of t^j Z_S gives ∫ t^j W_S(t)dt=0 for j≤d and 1≤|S|≤k. A global phase derivative is scalar and tracelessness kills it. These first-order conditions already force the action bound.

```math
\int_0^1 t^j W_S(t)\,dt=0,\qquad 0\le j\le d.
```

At equal time $`W_S^\dagger W_T=W_{S\triangle T}`$, even for entangling controls. In operator norm $`\mathrm{Var}(W_S)\le 2\sum_{i\in S}A_i`$ where $`A_i=\sum_{a:i\in R_a}\int\|H_a\|\,dt`$, by the commutator bound before conjugation, including pulse paths. Summing these site budgets gives A.

## A family of almost orthogonal time profiles

Set r=floor(k/2), B=binom(n,r), m=floor(d/2)+1 and D=2^n. Use the Bm matrix-valued functions $`F_{S,l}(t)=T_l(2t-1)W_S(t)`$, |S|=r, $`0\le l\lt m`$, T_l the Chebyshev polynomial. Regard each as an operator from C^D to L²([0,1],C^D). Cross-Gram blocks for distinct supports vanish by the moment conditions since 2m−2≤d and 2r≤k.

Same-support Gram blocks are the scalar polynomial Gram tensored with identity. These have operator norm ≤π/2 by changing variable 2t−1=cos θ and bounding the integration weight sin θ/2 by 1/2. Each function has squared Hilbert–Schmidt norm divided by D equal to ∫T_l² dt≥1/3 by integration. The synthesis map takes one D-dimensional vector per function and sums their images. Its squared norm is the operator norm of this block Gram matrix and hence at most π/2.

## Why few changes cannot work

Project all functions onto constants on K equal time bins. The sum of projected squared norms divided by D is at most πK/2 since the projection has rank KD. For an individual function with sup norm at most one the lost normalized squared norm is at most 2 Var(F)/K. Approximate by a value inside each bin, bound squared deviation by twice the bin variation and sum. Here $`\mathrm{Var}(F)\le 2l+2\sum_{i\in S}A_i`$. Average over S,l to get

```math
\frac{Bm}{3}\le\frac{\pi K}{2}+\frac{4Bm}{K}\left(m+\frac{rA}{n}\right).
```

Taking K=floor(Bm/20) forces m+rA/n≥cBm for a numerical c>0. For n sufficiently large, B absorbs the isolated m. This proves the lower bound, including for smoothly shaped and simultaneous controls.

## A binary table of sign patterns

Choose a binary sign table of strength k on n columns with M=O_k(n^r) rows. For completeness take a binary field of size 2^b just above n and label each column by a distinct nonzero x. Form binary columns from (x,x³,…,x^(2r−1)) in any field basis, appending a 1 for odd k. For every binary row label y include signs (−1) to the binary dot product with each column.

Any nonempty set of at most 2r columns has nonzero sum. Otherwise odd power sums vanish, hence all powers 1 through 2r vanish by squaring, contradicting the invertible initial square Vandermonde matrix on distinct nonzero points. The appended bit rules out 2r+1 columns. Every product of at most k distinct signs therefore has zero average. There are $`M=2^{br+(k\bmod 2)}`$ rows.

## Assigning time to the signs

Bisect the interval simultaneously for the d+1 measures t^j dt and repeat on each piece regarded as a union of intervals until M equal-moment color classes exist. The Hobby–Rice theorem on each restricted union adds at most d+1 new cut points per split, so at most (d+1)(M−1) cuts total. For exact algebraic schedules one can enumerate cut orders and colorings and solve the real polynomial equalities and order inequalities using real quantifier elimination, with no efficiency claim.

Assign one table row to each class. At each boundary toggle changed signs by local X π-pulses, entering and restoring the identity frame at the endpoints. Every drift monomial now integrates to zero. Commutativity in the toggling frame gives exact cancellation for arbitrary amplitudes. Each transition costs at most nπ/2, proving the upper bound.

[Model and claim](result.md) · [Related work](../references/README.md) · [Reproduction guide](../verification/README.md)
