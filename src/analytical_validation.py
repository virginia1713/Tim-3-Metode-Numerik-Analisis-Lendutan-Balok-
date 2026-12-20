import numpy as np

def lendutan_analitik(x, p):
    """Rumus eksak balok sederhana dengan beban titik (superposisi)."""
    L = p["L"]
    EI = p["E"] * p["I"]
    loads = [(p["P1"], p["a"]), (p["P2"], p["a"] + p["b1"])]

    y = np.zeros_like(x)
    for P, a in loads:
        b = L - a
        for i, xi in enumerate(x):
            if xi <= a:
                y[i] += -(P * b * xi) / (6 * L * EI) * (L**2 - b**2 - xi**2)
            else:
                y[i] += -(P * b / (6 * L * EI)) * (
                    (L / b) * (xi - a)**3 + (L**2 - b**2) * xi - xi**3
                )
    return y
