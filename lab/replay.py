"""Numerical counterexamples for two stipulated mechanics models."""
from math import cos, hypot, isclose, pi, sin, sqrt


def invariants(x, y, px, py, h):
    energy = (x*x+y*y+px*px+py*py)/2
    return energy, x*py-y*px, energy-h*(x*px+y*py)/2


def orbit(h, steps, kick_drift):
    x, y, px, py = 1.0, 0.0, 0.0, 0.5
    max_e = max_l = max_m = 0.0
    for _ in range(steps):
        pn_x, pn_y = px-h*x, py-h*y
        vx, vy = (pn_x, pn_y) if kick_drift else (px, py)
        x, y, px, py = x+h*vx, y+h*vy, pn_x, pn_y
        e, l, mod = invariants(x, y, px, py, h)
        max_e, max_l, max_m = (max(max_e, abs(e-.625)), max(max_l, abs(l-.5)),
                               max(max_m, abs(mod-.625)))
    t = h * steps
    return e, l, mod, max_e, max_l, max_m, hypot(x-cos(t), y-.5*sin(t))


def hoop(omega_squared, h=.005, steps=1000):
    a, v = pi/6, 0.0
    crossing = None
    max_angle = a

    def accel(th):
        return sin(th)*(omega_squared*cos(th)-1)

    def hamiltonian(th, p):
        return p*p/2+1-cos(th)-omega_squared*sin(th)**2/2

    start_h = hamiltonian(a, v)
    max_h = 0.0
    for i in range(1, steps+1):
        a1, v1 = v, accel(a)
        a2, v2 = v+h*v1/2, accel(a+h*a1/2)
        a3, v3 = v+h*v2/2, accel(a+h*a2/2)
        a4, v4 = v+h*v3, accel(a+h*a3)
        new_a = a+h*(a1+2*a2+2*a3+a4)/6
        new_v = v+h*(v1+2*v2+2*v3+v4)/6
        if crossing is None and a < pi/3 <= new_a:
            f = (pi/3-a)/(new_a-a)
            cross_v = v+f*(new_v-v)
            cross_h = hamiltonian(pi/3, cross_v)
            delta_e = cross_h-start_h+omega_squared*(sin(pi/3)**2-sin(pi/6)**2)
            crossing = ((i-1+f)*h, cross_v, delta_e)
        a, v = new_a, new_v
        max_angle = max(max_angle, a)
        max_h = max(max_h, abs(hamiltonian(a, v)-start_h))
    return start_h, max_h, max_angle, crossing


def main():
    eager = orbit(.1, 100, False)
    assert isclose(eager[0], .625*1.01**100) and isclose(eager[1], .5*1.01**100)
    standard = orbit(.1, 100, True)
    fine = orbit(.05, 200, True)
    assert all(max(o[4:6]) < 1e-12 for o in (standard, fine))
    assert .02 < standard[3] < .021 and .009 < fine[3] < .01
    assert .029 < standard[-1] < .031 and .013 < fine[-1] < .016
    unstable = orbit(2, 5, True)
    assert unstable[:3] == (133.125, .5, .625)
    driven_h, drift, _, crossing = hoop(2)
    assert isclose(driven_h, .75-sqrt(3)/2) and drift < 2e-10
    assert crossing is not None
    assert abs(crossing[1]-sqrt(2-sqrt(3))) < 1e-5 and abs(crossing[2]-1) < 1e-5
    _, stationary_drift, max_angle, still = hoop(0)
    assert stationary_drift < 2e-10 and max_angle <= pi/6+1e-10 and still is None
    print(f"Forward Euler at t=10: E={eager[0]:.6f}, Lz={eager[1]:.6f}")
    for h, o in [(0.1, standard), (0.05, fine), (2, unstable)]:
        print(f"Kick–drift h={h}: max |ΔE|={o[3]:.6f}, position error={o[-1]:.6f}")
    print(f"Driven hoop: H={driven_h:.8f}, first crossing θ speed={crossing[1]:.6f}, ΔE={crossing[2]:.6f}")
    print("Nine checks passed, including the stationary control.")


if __name__ == "__main__":
    main()
