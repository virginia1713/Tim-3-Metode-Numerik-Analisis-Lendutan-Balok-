def get_parameters():
    """Parameter balok sederhana (2 beban terpusat, L = 6 m)."""
    return {
        "L": 6.0,          # Panjang bentang (m)
        "a": 2.0,          # Jarak A ke C (m)
        "b1": 3.0,         # Jarak C ke D (m)
        "b2": 1.0,         # Jarak D ke B (m)
        "P1": 1.5e3,       # Beban P1 di C (N) -> 1.5 kN
        "P2": 2.0e3,       # Beban P2 di D (N) -> 2.0 kN
        "E": 200e9,        # Modulus Elastisitas baja (Pa)
        "I": 1.0e-5,       # Momen Inersia penampang (m^4)
    }

def hitung_reaksi(p):
    L = p["L"]
    x1 = p["a"]
    x2 = p["a"] + p["b1"]
    P1, P2 = p["P1"], p["P2"]

    R_A = (P1 * (L - x1) + P2 * (L - x2)) / L
    R_B = (P1 * x1 + P2 * x2) / L
    return R_A, R_B

def momen_lentur(x, p):
    x1 = p["a"]
    x2 = p["a"] + p["b1"]
    P1, P2 = p["P1"], p["P2"]
    R_A, _ = hitung_reaksi(p)

    M = R_A * x
    if x > x1:
        M -= P1 * (x - x1)
    if x > x2:
        M -= P2 * (x - x2)
    return M
