# Offline numerical checks

Run `python3 lab/replay.py` from the repository root (Python 3.9+, standard library only). It compares forward and kick–drift Euler with the exact oscillator at the same t, checks the scheme-specific quadratic, then integrates the bead equation using RK4 and a stationary control. The first-passage sample is interpolated between bracketing steps. Energy and torque/work checks refer to stipulated ideal models; this is not an experiment or a hardware design.
