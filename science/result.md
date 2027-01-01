# The control model and resource count

For dense unknown commuting k-body spin drift polynomial in time through degree d, the minimum total control action for exact ancilla-free refocusing is $`\Theta_k((d+1)n^{1+\lfloor k/2\rfloor})`$ even allowing entangling controls charged by support.

```math
A_{\min}=\Theta_k\left((d+1)n^{1+\lfloor k/2\rfloor}\right).
```

## Which operations count?

Write Z_S for a Pauli Z on each site in S and identity elsewhere. On the normalized interval [0,1] take the unknown drift to be

```math
H_{\mathrm{drift}}(t)=\sum_{1\le |S|\le k}h_S(t) Z_S.
```

Every coefficient of every real polynomial through degree d may vary independently in a neighborhood of zero. Fix k≥2. Use no protected workspace, ancilla, measurement or feedback. Control is an open-loop sum of Hermitian generators H_a(t), each on support R_a. Count the operator norm of each generator integrated over time and weighted by its number of sites.

```math
A=\sum_a |R_a|\int\|H_a(t)\|\,dt.
```

Include instantaneous pulses by charging their generator action along the pulse path. The unknown drift contributes no evolution during these ideal zero-duration pulses. Require the final channel be identity for every allowed drift. Constants in the scaling are uniform in d≥0 for n sufficiently large depending on k. For bounded-body controls the support weighting changes cost only by a bounded factor. This is an action result, with ideal impulsive controls allowed. No finite-bandwidth or timing precision bound is asserted.

## An exact echo

A fixed control path refocuses the array if the final evolution is a scalar multiple of identity for every allowed drift. This preserves the entire register, including external entanglement. The goal differs from approximating a time-reversed evolution to a given order. The construction works at every drift amplitude. The lower bound only needs the promise near zero.

## Physical meaning

A simultaneous π rotation on all n sites has action of order n under local implementation, even though it occupies one switching instant. The theorem charges each addressed site and allows arbitrary continuous control on the lower-bound side. Timing resolution, peak power and the computational cost of finding the switching times are separate resources.

## A concrete case

For seven sites and k=2, the nonzero three-bit columns yield eight sign patterns. For affine drift, divide the interval into 16 equal pieces and run the patterns forward then in reverse. Each pattern receives two mirror intervals. Their total length is 1/8 and their first moment is 1/16. Consequently every one-site and two-site sign receives zero integrated weight against both a constant and a linear term.

[Continue to the proof](action.md) · [Prior work](../references/README.md) · [Finite checks](../verification/README.md)
