import numpy as np
from src.beam_model import momen_lentur

def rk4_lendutan(theta0, x_grid, L, beban_list, RA, EI):
    """
    Menyelesaikan sistem PDB orde 1 menggunakan Metode Runge-Kutta Orde 4 (RK4):
    dy/dx = theta
    d(theta)/dx = M(x) / EI
    Catatan: tanda negatif (-) dipakai agar lendutan ke bawah bernilai negatif.
    """
    n = len(x_grid)
    y = np.zeros(n)
    theta = np.zeros(n)
    y[0] = 0.0
    theta[0] = theta0

    for i in range(n - 1):
        h = x_grid[i + 1] - x_grid[i]
        xi = x_grid[i]

        k1_y = theta[i]
        k1_t = -momen_lentur(xi, L, beban_list, RA) / EI

        k2_y = theta[i] + 0.5 * h * k1_t
        k2_t = -momen_lentur(xi + 0.5 * h, L, beban_list, RA) / EI

        k3_y = theta[i] + 0.5 * h * k2_t
        k3_t = -momen_lentur(xi + 0.5 * h, L, beban_list, RA) / EI

        k4_y = theta[i] + h * k3_t
        k4_t = -momen_lentur(xi + h, L, beban_list, RA) / EI

        y[i + 1] = y[i] + (h / 6.0) * (k1_y + 2 * k2_y + 2 * k3_y + k4_y)
        theta[i + 1] = theta[i] + (h / 6.0) * (k1_t + 2 * k2_t + 2 * k3_t + k4_t)

    return y, theta

def secant_shooting(x_grid, L, beban_list, RA, EI, tol=1e-12, max_iter=50):
    """
    Metode Akar Persamaan (Secant) untuk mencari sudut kemiringan awal theta(0)
    sehingga memenuhi syarat batas ujung kanan y(L) = 0.
    """
    t0 = -0.01  # Tebakan awal 1
    t1 = 0.01   # Tebakan awal 2

    f0 = rk4_lendutan(t0, x_grid, L, beban_list, RA, EI)[0][-1]
    f1 = rk4_lendutan(t1, x_grid, L, beban_list, RA, EI)[0][-1]

    for iterasi in range(1, max_iter + 1):
        if abs(f1) < tol:
            break
        t2 = t1 - f1 * (t1 - t0) / (f1 - f0)
        t0, f0 = t1, f1
        t1 = t2
        f1 = rk4_lendutan(t1, x_grid, L, beban_list, RA, EI)[0][-1]

    y_sol, theta_sol = rk4_lendutan(t1, x_grid, L, beban_list, RA, EI)
    return y_sol, theta_sol, t1, iterasi
