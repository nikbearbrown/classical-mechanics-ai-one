# Compare numerical orbits in phase space

The central oscillator gives a useful reference because the exact trajectory, exact energy and angular momentum are known. Compare two updates at equal step size h:

| Method | Update |
| --- | --- |
| Forward Euler | q_new = q + h p; p_new = p − h q, both from old values |
| Kick–drift symplectic Euler | p_new = p − h q; q_new = q + h p_new |

Forward Euler multiplies both E and ℓ by 1+h² per step in this model. To see the energy factor, expand squared norms: the mixed dot products cancel. At h = 0.1 after 100 steps, E grows from 0.625 to about 1.6905 and ℓ rises from 0.5 to about 1.3524. A rounded graphic may conceal the growth; an invariant trace does not.

Kick–drift preserves angular momentum because the kick is parallel to q and the drift is along the new p. It also preserves the specific quadratic E_h = E − (h/2)q·p for this oscillator. Check by substituting both update equations. The physical E typically oscillates instead of remaining exactly constant. At h = 0.1 up to t = 10 its maximum absolute drift from the initial E is about 0.0204, while its final position still misses by about 0.0298. One invariant passing doesn't tell you the phase error is small.

For each scalar pair (q,p) the kick–drift map has determinant 1 and trace 2−h². Determinant 1 alone does not make trajectories bounded. At h = 2 the repeated eigenvalue −1 can have a nontrivial Jordan block. The modified quadratic is only semidefinite there. By five such steps (t = 10), physical E for this exact initial condition reaches 133.125 even as ℓ stays 0.5 and E_h stays 0.625. Do not extrapolate usable step size from the word “symplectic.”

**Try:** Before running the [lab](../lab/README.md), predict what halving h should do to the errors over the same ten units of time. Compare position at the same t, not after the same number of steps.

[Next: Name the conserved energy](05-name-the-energy.md)
