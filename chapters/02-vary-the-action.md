# Vary the action and check the force

Write the reduced Lagrangian in the normalized variables:

```text
L = (θ̇² + Ω² sin²θ)/2 − (1 − cosθ).
```

It follows by inserting the prescribed motion into T − V, with the hoop restriction doing no virtual work in θ. Apply d(∂L/∂θ̇)/dt = ∂L/∂θ. The left side is θ̈ and the right side is Ω² sinθ cosθ − sinθ. The sign can be checked with the stationary hoop: Ω = 0 gives θ̈ = −sinθ, restoring the bead toward the bottom near θ = 0.

For a second derivation, project inertial acceleration on the unit tangent in the plane of the hoop. Differentiate the rotating coordinates with φ = Ωt. The projection contains the tangent term θ̈ and a contribution −Ω² sinθ cosθ from azimuthal acceleration. The smooth constraint reaction has no component along this tangent, and gravity projects to −sinθ. So θ̈ − Ω² sinθ cosθ = −sinθ, the same equation.

When Ω² > 1, small positive θ has acceleration approximately (Ω² − 1)θ, away from the bottom. That does not establish that every point on the hoop is unstable. With the fixed-drive constraint, another stationary angle solves cos θ = 1/Ω². For Ω² = 2, θ = π/3 is one such angle. Starting at θ = π/6 at rest is not starting on that equilibrium; kinetic energy can carry the bead through it.

For a second presentation of the rotating-hoop geometry, see [David Tong's Cambridge dynamics notes, §2.5.1](https://www.damtp.cam.ac.uk/user/tong/dynamics/dynhtml/S2.html). Check angle and energy zero conventions before comparing formulas.

**Try:** Show why θ̈ = 0 at π/3 does not imply θ̇ = 0 on arrival. Give the one experiment in which the bead can sit at π/3 at rest in this ideal model.

[Next: Reduce a central force](03-reduce-a-central-force.md)
