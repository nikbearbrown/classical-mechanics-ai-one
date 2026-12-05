# Reduce a central force

Now remove the drive and consider a different ideal system: a particle of unit mass in the plane with potential V(r) = r²/2. Use time and length units that set the oscillator frequency to one. Rotations leave the potential unchanged, so the polar angle φ is cyclic. Write L = (ṙ² + r²φ̇²)/2 − r²/2. The conserved pφ is ℓ = r²φ̇. In the radial equation, replace φ̇ by ℓ/r² after deriving the equation:

```text
r̈ = ℓ²/r³ − r
V_eff(r) = r²/2 + ℓ²/(2r²).
```

The effective potential describes radial motion at a fixed nonzero ℓ; it is not an extra physical force applied by an apparatus. Substituting φ̇ into the original Lagrangian and varying as though φ were never independent gives the wrong sign for the centrifugal term. Derive first or use a reduction that accounts for the cyclic momentum.

A second solution is easier in Cartesian coordinates. Newton's equation q'' = −q splits into two scalar oscillators. With q(0) = (1,0) and p(0) = (0,0.5), the path is q(t) = (cos t, 0.5 sin t). The physical Hamiltonian E = (|p|²+|q|²)/2 is 0.625; ℓ = x p_y − y p_x is 0.5. At t = π/2, r = 0.5. Substituting r = 0.5 and r = 1 into V_eff gives the same turning-point energy, confirming the two derivations agree on the radial range.

A conserved scalar can constrain a path without specifying its phase. Even E and ℓ together do not say where the particle is on the orbit at a particular clock time. Initial data and the equations remain relevant.

**Try:** Verify both invariants from the Cartesian formula. Why does inserting r = 0 in V_eff with ℓ ≠ 0 contradict the finite energy solution?

[Next: Compare numerical orbits](04-compare-numerical-orbits.md)
