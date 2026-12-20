import numpy as np
from src.beam_model import momen_lentur

def rk4_solve(theta0, p, n=200):
    """Menyelesaikan EI * y'' = M(x) menggunakan RK4."""
    L = p["L"]
    EI = p["E"] * p["I"]
    h = L / n

    x = np.linspace(0, L, n + 1)
    y = np.zeros(n + 1)       # Lendutan (m)
    theta = np.zeros(n + 1)   # Kemiringan y'(x) (rad)

    y[0] = 0.0                # Syarat batas y(0) = 0
    theta[0] = theta0

    for i in range(n):
        xi = x[i]
        yi, ti = y[i], theta[i]

        k1_y = ti
        k1_t = momen_lentur(xi, p) / EI

        k2_y = ti + 0.5 * h * k1_t
        k2_t = momen_lentur(xi + 0.5 * h, p) / EI

        k3_y = ti + 0.5 * h * k2_t
        k3_t = momen_lentur(xi + 0.5 * h, p) / EI

        k4_y = ti + h * k3_t
        k4_t = momen_lentur(xi + h, p) / EI

        y[i + 1] = yi + (h / 6.0) * (k1_y + 2*k2_y + 2*k3_y + k4_y)
        theta[i + 1] = ti + (h / 6.0) * (k1_t + 2*k2_t + 2*k3_t + k4_t)

    return x, y, theta

def secant_shooting(p, n=200, tol=1e-9, max_iter=50):
    """Mencari akar theta0 sehingga y(L) = 0 dengan Metode Secant."""
    s0, s1 = -0.001, -0.005
    _, y0, _ = rk4_solve(s0, p, n)
    _, y1, _ = rk4_solve(s1, p, n)
    f0, f1 = y0[-1], y1[-1]

    for _ in range(max_iter):
        if abs(f1 - f0) < 1e-15:
            break
        s2 = s1 - f1 * (s1 - s0) / (f1 - f0)
        x, y, theta = rk4_solve(s2, p, n)
        f2 = y[-1]
        if abs(f2) < tol:
            return s2, x, y, theta
        s0, f0 = s1, f1
        s1, f1 = s2, f2

    return s1, x, y, theta
