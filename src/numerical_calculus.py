import numpy as np

def integrasi_simpson(x, theta):
    """Menghitung ulang lendutan y(x) = integral(theta) dx dengan Simpson 1/3."""
    n = len(x) - 1
    h = x[1] - x[0]
    y_simp = np.zeros_like(x)

    for i in range(2, n + 1, 2):
        y_simp[i] = y_simp[i - 2] + (h / 3.0) * (theta[i - 2] + 4*theta[i - 1] + theta[i])
        y_simp[i - 1] = 0.5 * (y_simp[i - 2] + y_simp[i])

    return y_simp

def diferensiasi_central(x, y):
    """Mencari turunan pertama dy/dx dengan Central Difference."""
    h = x[1] - x[0]
    dydx = np.zeros_like(y)
    dydx[1:-1] = (y[2:] - y[:-2]) / (2 * h)
    dydx[0] = (y[1] - y[0]) / h
    dydx[-1] = (y[-1] - y[-2]) / h
    return dydx
