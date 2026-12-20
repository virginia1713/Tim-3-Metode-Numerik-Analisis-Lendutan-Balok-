import numpy as np
import matplotlib.pyplot as plt

# ==========================================
# PARAMETER SOAL (Gambar 48 & 49 - L = 6 m)
# ==========================================
# Jarak antar titik (meter)
a = 2.0   # Jarak A ke C (P1)
b1 = 3.0  # Jarak C ke D (P2)
b2 = 1.0  # Jarak D ke B

L = a + b1 + b2  # Total panjang bentang (6 m)

# Beban terpusat (kN)
P1 = 1.5  # di titik C
P2 = 2.0  # di titik D

# Posisi beban dari titik A (meter)
x_P1 = a
x_P2 = a + b1

# ==========================================
# PERHITUNGAN REAKSI TUMPUAN
# ==========================================
# Sigma M_B = 0  --> R_A * L - P1*(L - x_P1) - P2*(L - x_P2) = 0
R_A = (P1 * (L - x_P1) + P2 * (L - x_P2)) / L
# Sigma M_A = 0  --> R_B * L - P1*x_P1 - P2*x_P2 = 0
R_B = (P1 * x_P1 + P2 * x_P2) / L

print("=== HASIL PERHITUNGAN REAKSI TUMPUAN ===")
print(f"Panjang bentang (L) : {L:.2f} m")
print(f"Reaksi di A (R_A)   : {R_A:.3f} kN")
print(f"Reaksi di B (R_B)   : {R_B:.3f} kN")
print(f"Cek kesetimbangan   : R_A + R_B = {R_A + R_B:.3f} kN (Total beban = {P1 + P2:.3f} kN)\n")

# ==========================================
# PERHITUNGAN SFD (Gaya Lintang) & BMD (Momen)
# ==========================================
x = np.linspace(0, L, 1000)
V = np.zeros_like(x)  # Gaya Lintang (kN)
M = np.zeros_like(x)  # Momen Lentur (kNm)

for i, xi in enumerate(x):
    # Gaya lintang (SFD)
    if xi < x_P1:
        V[i] = R_A
    elif xi < x_P2:
        V[i] = R_A - P1
    else:
        V[i] = R_A - P1 - P2

    # Momen lentur (BMD)
    if xi <= x_P1:
        M[i] = R_A * xi
    elif xi <= x_P2:
        M[i] = R_A * xi - P1 * (xi - x_P1)
    else:
        M[i] = R_A * xi - P1 * (xi - x_P1) - P2 * (xi - x_P2)

# Nilai momen di titik penting (C dan D)
M_C = R_A * x_P1
M_D = R_A * x_P2 - P1 * (x_P2 - x_P1)

print("=== HASIL PERHITUNGAN MOMEN ===")
print(f"Momen di A (M_A)    : 0.000 kNm")
print(f"Momen di C (M_C)    : {M_C:.3f} kNm")
print(f"Momen di D (M_D)    : {M_D:.3f} kNm")
print(f"Momen di B (M_B)    : 0.000 kNm")

# ==========================================
# VISUALISASI GRAFIK SFD & BMD
# ==========================================
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 7), sharex=True)

# 1. Grafik SFD (Shear Force Diagram)
ax1.plot(x, V, color='blue', linewidth=2)
ax1.fill_between(x, V, 0, color='blue', alpha=0.2)
ax1.axhline(0, color='black', linewidth=1)
ax1.set_title('Shear Force Diagram (SFD) - Gaya Lintang', fontsize=12, fontweight='bold')
ax1.set_ylabel('Gaya Lintang (kN)')
ax1.grid(True, linestyle='--', alpha=0.6)

# Label nilai pada SFD
ax1.text(1.0, R_A + 0.1, f'+{R_A:.2f} kN', ha='center', color='blue', fontweight='bold')
ax1.text(3.5, (R_A - P1) - 0.3, f'{R_A - P1:.2f} kN', ha='center', color='blue', fontweight='bold')
ax1.text(5.5, (R_A - P1 - P2) + 0.15, f'{R_A - P1 - P2:.2f} kN', ha='center', color='blue', fontweight='bold')

# 2. Grafik BMD (Bending Moment Diagram)
ax2.plot(x, M, color='red', linewidth=2)
ax2.fill_between(x, M, 0, color='red', alpha=0.2)
ax2.axhline(0, color='black', linewidth=1)
ax2.set_title('Bending Moment Diagram (BMD) - Momen Lentur', fontsize=12, fontweight='bold')
ax2.set_xlabel('Posisi Balok x (m)')
ax2.set_ylabel('Momen Lentur (kNm)')
ax2.grid(True, linestyle='--', alpha=0.6)

# Label titik penting pada BMD
ax2.plot([0, x_P1, x_P2, L], [0, M_C, M_D, 0], 'ro')
ax2.text(x_P1, M_C + 0.15, f'M_C = {M_C:.2f} kNm', ha='center', color='red', fontweight='bold')
ax2.text(x_P2, M_D + 0.15, f'M_D = {M_D:.2f} kNm', ha='center', color='red', fontweight='bold')

plt.tight_layout()
plt.show()
