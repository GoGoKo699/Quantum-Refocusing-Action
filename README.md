# The control action required for a quantum echo

**How much control is needed to cancel every unknown interaction across an array?** For n spins with all diagonal Pauli terms through fixed order k ≥ 2, let every coefficient drift independently as a polynomial of degree at most d. The smallest support-weighted control action for exact refocusing scales as

```math
A_{\min}=\Theta_k\left((d+1)n^{1+\lfloor k/2\rfloor}\right).
```

The lower bound permits entangling controls with each generator charged by its support size. A schedule of local π pulses meets the same order by assigning balanced time moments to sign patterns. No extra register is available. The construction allows ideal instantaneous pulses and unrestricted timing precision.

## Read and reproduce

- [The control model and resource count](science/result.md)
- [Moment orthogonality and a matching sign schedule](science/action.md)
- [Learning guide and 30 milestones](learning/README.md) · [Related work](references/README.md)

Run `python3 verification/check.py` using Python 3.10 or later and the standard library. The [verification guide](verification/README.md) explains the finite examples and their limits.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
