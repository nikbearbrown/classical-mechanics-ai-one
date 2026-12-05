# Name the energy your model conserves

Return to the driven bead. The reduced Lagrangian does not contain time explicitly when Ω is constant. With p = θ̇, its Legendre transform gives the conserved reduced Hamiltonian H = p²/2 + 1 − cosθ − Ω² sin²θ/2. The bead's inertial mechanical energy E = T + V has a plus sign on the rotational term. Therefore E = H + Ω² sin²θ. A numerical check of H alone is not a check that E is constant.

Set Ω² = 2 and release from θ = π/6 at zero angular speed. The initial H is 3/4 − sqrt(3)/2 ≈ −0.1160254. At the first θ = π/3 crossing, the increasing branch has angular speed sqrt(2 − sqrt(3)) ≈ 0.517638. The bead's E has increased by Ω²(sin²(π/3) − sin²(π/6)) = 1 normalized unit. This isn't numerical drift.

Check the work independently. The bead's angular momentum about the vertical axis is L_z = Ω sin²θ. The drive's angular speed is constant, and the contact's tangential azimuthal force supplies torque τ_z = dL_z/dt; gravity supplies none about that axis. Its power on the bead is Ωτ_z because the remaining tangent component of the velocity is along θ, where the ideal constraint supplies no force. Integrating gives drive work ΩΔL_z = ΔE. For a stationary hoop Ω = 0, H equals E and there is no such power transfer. Do not apply the constant-drive derivation to a freely rotating hoop.

The logic runs in both directions: if E drifts in the closed central oscillator, investigate the numerical method; if E changes in the driven case while H remains constant, check torque and work before declaring a bug. The [dynamics dossier](../practice/dynamics-dossier.md) asks you to explain both with actual calculations.

**Try:** Suppose a simulation displays only H and “energy conserved.” Which missing channel would distinguish numerical fidelity from the mistaken claim that the bead's physical mechanical energy cannot change?
