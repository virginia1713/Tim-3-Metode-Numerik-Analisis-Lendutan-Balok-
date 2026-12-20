import numpy as np
import matplotlib.pyplot as plt
from src.beam_model import get_parameters, hitung_reaksi, momen_lentur
from src.ode_shooting import secant_shooting
from src.numerical_calculus import integrasi_simpson, diferensiasi_central
from src.analytical_validation import lendutan_analitik

def main():
    p = get_parameters()
    L = p["L"]
    R_A, R_B = hitung_reaksi(p)

    # 1. RK4 + Secant Shooting Method
    theta0, x, y_rk4, theta_rk4 = secant_shooting(p, n=200)

    # 2. Integrasi Numerik (Simpson 1/3)
    y_simpson = integrasi_simpson(x, theta_rk4)

    # 3. Diferensiasi Numerik (Central Difference)
    dydx_num = diferensiasi_central(x, y_rk4)

    # 4. Solusi Analitik (Validasi)
    y_eksak = lendutan_analitik(x, p)

    # Konversi ke milimeter (mm) agar mudah dibaca
    y_rk4_mm = y_rk4 * 1000
    y_simp_mm = y_simpson * 1000
    y_eksak_mm = y_eksak * 1000

    # Lendutan maksimum & batas izin (L / 360)
    idx_max = np.argmin(y_rk4_mm)
    y_max_mm = abs(y_rk4_mm[idx_max])
    x_max = x[idx_max]
    batas_izin_mm = (L * 1000) / 360.0
    error_maks = np.max(np.abs(y_rk4_mm - y_eksak_mm))

    print("=== HASIL ANALISIS LENDUTAN BALOK (TIM 3) ===")
    print(f"Reaksi Tumpuan       : R_A = {R_A/1000:.3f} kN | R_B = {R_B/1000:.3f} kN")
    print(f"Kemiringan Awal      : theta_0 = {theta0:.6f} rad (hasil Secant)")
    print(f"Lendutan Maksimum    : {y_max_mm:.4f} mm di posisi x = {x_max:.3f} m")
    print(f"Batas Izin (L/360)   : {batas_izin_mm:.4f} mm")
    print(f"Status Keamanan      : {'AMAN' if y_max_mm <= batas_izin_mm else 'TIDAK AMAN'}")
    print(f"Error Maks vs Eksak  : {error_maks:.6e} mm")

    # Visualisasi Grafik
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 8), sharex=True)

    # Plot 1: Kurva Lendutan
    ax1.plot(x, y_rk4_mm, 'b-', linewidth=2.5, label='RK4 + Secant (Numerik)')
    ax1.plot(x, y_simp_mm, 'g--', linewidth=1.8, label='Integrasi Simpson 1/3')
    ax1.plot(x, y_eksak_mm, 'r:', linewidth=2.2, label='Solusi Analitik (Eksak)')
    ax1.axhline(-batas_izin_mm, color='orange', linestyle='-.', label=f'Batas Izin L/360 ({batas_izin_mm:.2f} mm)')
    ax1.plot(x_max, y_rk4_mm[idx_max], 'ko', markersize=7)
    ax1.annotate(f'Max: {y_max_mm:.3f} mm\ndi x={x_max:.2f} m',
                 xy=(x_max, y_rk4_mm[idx_max]),
                 xytext=(x_max - 1.2, y_rk4_mm[idx_max] + 0.5),
                 arrowprops=dict(arrowstyle='->'))
    ax1.set_title('Kurva Lendutan Balok Sederhana (Numerik vs Analitik)', fontweight='bold')
    ax1.set_ylabel('Lendutan y (mm)')
    ax1.grid(True, linestyle='--', alpha=0.6)
    ax1.legend()

    # Plot 2: Kemiringan (Diferensiasi Numerik)
    ax2.plot(x, dydx_num, 'm-', linewidth=2, label="Kemiringan dy/dx (Central Difference)")
    ax2.axhline(0, color='black', linewidth=1)
    ax2.plot(x_max, dydx_num[idx_max], 'ko', label='Titik dy/dx = 0 (Lendutan Maks)')
    ax2.set_title('Kurva Kemiringan Balok (Diferensiasi Numerik)', fontweight='bold')
    ax2.set_xlabel('Posisi x (m)')
    ax2.set_ylabel('Kemiringan (rad)')
    ax2.grid(True, linestyle='--', alpha=0.6)
    ax2.legend()

    plt.tight_layout()
    plt.savefig("grafik_lendutan_balok.png", dpi=150)
    plt.show()

if __name__ == "__main__":
    main()
