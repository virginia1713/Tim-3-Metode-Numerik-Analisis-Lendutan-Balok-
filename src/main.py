import os
import csv
import numpy as np
import matplotlib.pyplot as plt
from src.beam_model import load_parameters, hitung_reaksi_tumpuan, momen_lentur
from src.ode_shooting import secant_shooting
from src.numerical_calculus import lendutan_simpson, diferensiasi_central_dan_maksimum
from src.analytical_validation import lendutan_analitik

def main():
    os.makedirs("hasil", exist_ok=True)
    params = load_parameters()

    L = params["panjang_bentang_m"]
    beban_list = params["beban_terpusat"]
    E = params["material_dan_profil"]["E_kN_m2"]
    I = params["material_dan_profil"]["I_m4"]
    EI = E * I
    n = params["jumlah_grid_n"]

    x_grid = np.linspace(0, L, n + 1)
    RA, RB = hitung_reaksi_tumpuan(L, beban_list)
    M_vals = momen_lentur(x_grid, L, beban_list, RA)

    # 1. Metode Shooting (Secant + RK4)
    y_rk4, theta_rk4, theta0, jml_iter = secant_shooting(x_grid, L, beban_list, RA, EI)

    # 2. Metode Integrasi Numerik (Simpson 1/3)
    y_simpson = lendutan_simpson(x_grid, M_vals, EI)

    # 3. Diferensiasi Numerik & Titik Maksimum
    dydx_num, x_maks, y_maks = diferensiasi_central_dan_maksimum(x_grid, y_rk4)

    # 4. Solusi Analitik & Analisis Galat
    y_eksak = lendutan_analitik(x_grid, L, beban_list, RA, EI)
    galat_rk4 = np.max(np.abs(y_rk4 - y_eksak))
    galat_simpson = np.max(np.abs(y_simpson - y_eksak))

    # Batas lendutan izin (L/180 sesuai referensi LRFD)
    batas_izin = L / 180.0
    status_aman = "AMAN" if abs(y_maks) <= batas_izin else "TIDAK AMAN"

    print("=== HASIL ANALISIS LENDUTAN BALOK SEDERHANA (KELOMPOK 3) ===")
    print(f"Reaksi Tumpuan       : RA = {RA:.3f} kN | RB = {RB:.3f} kN")
    print(f"Kekakuan Lentur (EI) : {EI:.2f} kNm^2")
    print(f"Sudut Awal theta(0)  : {theta0:.6f} rad (konvergen dalam {jml_iter} iterasi Secant)")
    print(f"Lendutan Maksimum    : {abs(y_maks)*1000:.4f} mm pada x = {x_maks:.3f} m")
    print(f"Batas Lendutan Izin  : {batas_izin*1000:.2f} mm (L/180) -> Status: {status_aman}")
    print(f"Galat Maksimum RK4   : {galat_rk4:.3e} m")
    print(f"Galat Maks Simpson   : {galat_simpson:.3e} m")

    # Simpan tabel hasil ke CSV
    with open("hasil/tabel_lendutan.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["x (m)", "Momen (kNm)", "y_RK4 (mm)", "y_Simpson (mm)", "y_Analitik (mm)", "Galat_RK4 (mm)"])
        for i in range(0, len(x_grid), 50):  # sampling tiap 0.5 m
            writer.writerow([
                round(x_grid[i], 2),
                round(M_vals[i], 4),
                round(y_rk4[i] * 1000, 4),
                round(y_simpson[i] * 1000, 4),
                round(y_eksak[i] * 1000, 4),
                f"{abs(y_rk4[i] - y_eksak[i]) * 1000:.2e}"
            ])

    # Plot Grafik BMD & Kurva Lendutan
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 7), sharex=True)

    ax1.plot(x_grid, M_vals, color="darkred", lw=2, label="Bending Moment M(x)")
    ax1.fill_between(x_grid, M_vals, color="salmon", alpha=0.3)
    ax1.set_ylabel("Momen Lentur (kNm)")
    ax1.set_title("Diagram Momen Lentur & Kurva Lendutan Balok Sederhana (Kelompok 3)")
    ax1.grid(True, linestyle="--", alpha=0.6)
    ax1.legend()

    ax2.plot(x_grid, y_eksak * 1000, "k-", lw=3, label="Solusi Analitik (Eksak)")
    ax2.plot(x_grid, y_rk4 * 1000, "b--", lw=2, label="Metode Shooting (RK4 + Secant)")
    ax2.plot(x_grid, y_simpson * 1000, "g:", lw=2, label="Integrasi Numerik (Simpson 1/3)")
    ax2.scatter([x_maks], [y_maks * 1000], color="red", zorder=5,
                label=f"Maks: {abs(y_maks)*1000:.2f} mm di x={x_maks:.2f} m")
    ax2.set_xlabel("Posisi Sepanjang Bentang Balok x (m)")
    ax2.set_ylabel("Lendutan y (mm)")
    ax2.grid(True, linestyle="--", alpha=0.6)
    ax2.legend()

    plt.tight_layout()
    plt.savefig("hasil/kurva_lendutan.png", dpi=300)
    print("Grafik disimpan ke 'hasil/kurva_lendutan.png' dan tabel ke 'hasil/tabel_lendutan.csv'.")

if __name__ == "__main__":
    main()
