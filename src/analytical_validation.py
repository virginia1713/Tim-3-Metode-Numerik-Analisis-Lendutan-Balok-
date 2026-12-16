import numpy as np

def lendutan_analitik(x_grid, L, beban_list, RA, EI):
    """
    Solusi eksak (analitik) persamaan Euler-Bernoulli menggunakan Fungsi Macaulay:
    EI * y(x) = - (1/6)*RA*x^3 + sum( (1/6)*P_i*<x - a_i>^3 ) + C1*x
    """
    x = np.asarray(x_grid, dtype=float)
    suku_beban_L = sum((1.0 / 6.0) * b["gaya_kN"] * (L - b["posisi_m"])**3 for b in beban_list)
    C1 = ((1.0 / 6.0) * RA * (L**3) - suku_beban_L) / L

    EI_y = -(1.0 / 6.0) * RA * (x**3) + C1 * x
    for b in beban_list:
        P = b["gaya_kN"]
        a = b["posisi_m"]
        EI_y += np.where(x > a, (1.0 / 6.0) * P * ((x - a)**3), 0.0)

    return EI_y / EI
