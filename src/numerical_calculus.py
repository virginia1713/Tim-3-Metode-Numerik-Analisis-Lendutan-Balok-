import numpy as np

def integrasi_simpson_kumulatif(f_vals, h):
    """
    Menghitung integral kumulatif menggunakan aturan Simpson 1/3 gabungan
    (dengan koreksi trapesium pada langkah ganjil).
    """
    n = len(f_vals)
    integral = np.zeros(n)
    for i in range(1, n):
        if i % 2 == 0:
            # Simpson 1/3 penuh dari 0 sampai i
            integral[i] = (h / 3.0) * (
                f_vals[0]
                + 4.0 * np.sum(f_vals[1:i:2])
                + 2.0 * np.sum(f_vals[2:i-1:2])
                + f_vals[i]
            )
        else:
            # Simpson 1/3 sampai i-1 ditambah 1 segmen trapesium
            integral[i] = integral[i - 1] + 0.5 * h * (f_vals[i - 1] + f_vals[i])
    return integral

def lendutan_simpson(x_grid, M_vals, EI):
    """Menghitung kurva lendutan melalui integrasi numerik ganda dari -M(x)/EI."""
    h = x_grid[1] - x_grid[0]
    L = x_grid[-1]
    kurvatur = -M_vals / EI

    # Integral pertama: theta(x) tanpa konstanta integrasi C1
    theta_tanpa_C1 = integrasi_simpson_kumulatif(kurvatur, h)
    # Integral kedua: y(x) tanpa C1*x
    y_tanpa_C1 = integrasi_simpson_kumulatif(theta_tanpa_C1, h)

    # Terapkan syarat batas y(L) = 0 -> y_tanpa_C1(L) + C1 * L = 0
    C1 = -y_tanpa_C1[-1] / L
    y_simpson = y_tanpa_C1 + C1 * x_grid
    return y_simpson

def diferensiasi_central_dan_maksimum(x_grid, y_vals):
    """
    Menghitung turunan pertama (dy/dx) dengan Metode Selisih Pusat (Central Difference)
    dan mencari posisi serta nilai lendutan maksimum (di mana dy/dx = 0).
    """
    h = x_grid[1] - x_grid[0]
    dydx = np.zeros_like(y_vals)

    # Selisih maju & mundur untuk titik ujung
    dydx[0] = (-3 * y_vals[0] + 4 * y_vals[1] - y_vals[2]) / (2 * h)
    dydx[-1] = (3 * y_vals[-1] - 4 * y_vals[-2] + y_vals[-3]) / (2 * h)

    # Selisih pusat orde O(h^2) untuk titik interior
    dydx[1:-1] = (y_vals[2:] - y_vals[:-2]) / (2 * h)

    # Cari indeks perubahan tanda kemiringan (dy/dx melewati nol)
    idx_maks = int(np.argmin(y_vals))
    x_maks = x_grid[idx_maks]
    y_maks = y_vals[idx_maks]
    return dydx, x_maks, y_maks
