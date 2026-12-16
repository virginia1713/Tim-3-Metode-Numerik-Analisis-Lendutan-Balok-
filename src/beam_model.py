import json
import numpy as np

def load_parameters(filepath="data/parameter_balok.json"):
    with open(filepath, "r") as f:
        return json.load(f)

def hitung_reaksi_tumpuan(L, beban_list):
    """Menghitung reaksi tumpuan sendi A (RA) dan rol B (RB) secara statika."""
    # Sigma MB = 0 -> RA * L - sum(P_i * (L - x_i)) = 0
    momen_ke_B = sum(b["gaya_kN"] * (L - b["posisi_m"]) for b in beban_list)
    RA = momen_ke_B / L
    total_beban = sum(b["gaya_kN"] for b in beban_list)
    RB = total_beban - RA
    return RA, RB

def momen_lentur(x, L, beban_list, RA):
    """Menghitung M(x) pada posisi x (mendukung input skalar maupun array numpy)."""
    x_arr = np.asarray(x, dtype=float)
    M = RA * x_arr
    for b in beban_list:
        P = b["gaya_kN"]
        a = b["posisi_m"]
        M = M - np.where(x_arr > a, P * (x_arr - a), 0.0)
    return float(M) if np.ndim(x) == 0 else M
