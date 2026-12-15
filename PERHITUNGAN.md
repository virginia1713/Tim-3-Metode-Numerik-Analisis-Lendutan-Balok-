"""
PERHITUNGAN BALOK TUMPUAN SEDERHANA DENGAN 2 BEBAN TERPUSAT
Reaksi Tumpuan, Gaya Lintang (SFD), dan Momen Lentur (BMD)

Sumber soal: Buku Mekanika Teknik Kelas X SMK (Kurikulum 2013), Gambar 48-49

Data soal:
  Bentang AB = 8 m, A = sendi, B = rol
  P1 = 1,5 kN di C (2 m dari A)
  P2 = 2   kN di D (5 m dari A)

Output:
  1. Perhitungan lengkap (dicetak di terminal)
  2. Gambar statika, SFD, dan BMD (disimpan sebagai hasil_sfd_bmd.png)
Jalankan:  python balok_sederhana.py
Butuh:     pip install numpy matplotlib
"""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Circle

JUDUL = "PERHITUNGAN BALOK SEDERHANA DENGAN 2 BEBAN TERPUSAT"

# ------------------------------------------------------------------
# DATA
# ------------------------------------------------------------------
L = 8.0                       # panjang bentang (m)
x1, P1 = 2.0, 1.5             # posisi dan besar P1 (m, kN)
x2, P2 = 5.0, 2.0             # posisi dan besar P2 (m, kN)
loads = [("P1", x1, P1), ("P2", x2, P2)]
titik = {"A": 0.0, "C": x1, "D": x2, "B": L}


def f(v, n=3):
    """Format angka dengan koma desimal ala Indonesia."""
    return f"{v:.{n}f}".replace(".", ",")


def judul(teks):
    print("\n" + teks)
    print("-" * len(teks))


# ------------------------------------------------------------------
# PERHITUNGAN
# ------------------------------------------------------------------
print("=" * 64)
print(JUDUL.center(64))
print("=" * 64)
print(f"Data : L = {f(L,0)} m | A = sendi | B = rol")
print(f"       P1 = {f(P1,1)} kN di C (x = {f(x1,0)} m dari A)")
print(f"       P2 = {f(P2,1)} kN di D (x = {f(x2,0)} m dari A, "
      f"{f(L-x2,0)} m dari B)")

# ---- 1. REAKSI TUMPUAN ----
judul("1. REAKSI TUMPUAN")
print("   SigmaH = 0")
print("   Tidak ada beban horizontal, jadi HA = 0")

RA = (P1 * (L - x1) + P2 * (L - x2)) / L
print("\n   SigmaMB = 0 (semua gaya dihitung terhadap titik B)")
print(f"   RA.{f(L,0)} - P1.{f(L-x1,0)} - P2.{f(L-x2,0)} = 0")
print(f"   RA.{f(L,0)} - {f(P1,1)}.{f(L-x1,0)} - {f(P2,0)}.{f(L-x2,0)} = 0")
print(f"   RA.{f(L,0)} - {f(P1*(L-x1),0)} - {f(P2*(L-x2),0)} = 0")
print(f"   RA.{f(L,0)} = {f(P1*(L-x1)+P2*(L-x2),0)}")
print(f"   RA = {f(P1*(L-x1)+P2*(L-x2),0)}/{f(L,0)} = {f(RA)} kN (naik)")

RB = (P1 * x1 + P2 * x2) / L
print("\n   SigmaMA = 0 (semua gaya dihitung terhadap titik A)")
print(f"   -RB.{f(L,0)} + P1.{f(x1,0)} + P2.{f(x2,0)} = 0")
print(f"   -RB.{f(L,0)} + {f(P1,1)}.{f(x1,0)} + {f(P2,0)}.{f(x2,0)} = 0")
print(f"   -RB.{f(L,0)} + {f(P1*x1,0)} + {f(P2*x2,0)} = 0")
print(f"   RB = {f(P1*x1+P2*x2,0)}/{f(L,0)} = {f(RB)} kN (naik)")

print("\n   Kontrol SigmaV = 0")
print("   RA + RB = P1 + P2")
print(f"   {f(RA)} + {f(RB)} = {f(P1,1)} + {f(P2,0)}")
print(f"   {f(RA+RB,2)} kN = {f(P1+P2,2)} kN -> "
      f"{'OK' if abs(RA+RB-P1-P2) < 1e-9 else 'TIDAK OK'}")

# ---- 2. GAYA LINTANG (SFD) ----
DA = RA
DC = RA - P1
DD = DC - P2
DB = DD + RB
judul("2. GAYA LINTANG (SFD)")
print("   Dihitung dari kiri: gaya ke atas (+), gaya ke bawah (-)")
print(f"   D_A = RA              = {f(DA)} kN")
print(f"   D_C = RA - P1         = {f(RA)} - {f(P1,1)} = {f(DC)} kN")
print(f"   D_D = D_C - P2        = {f(DC)} - {f(P2,0)} = {f(DD)} kN")
print(f"   D_B = D_D + RB        = {f(DD)} + {f(RB)} = {f(DB)} -> "
      f"{'OK' if abs(DB) < 1e-9 else 'TIDAK OK'}")
print("\n   Bentuk diagram:")
print(f"   A - C : konstan  {f(DA):>7} kN")
print(f"   C - D : konstan  {f(DC):>7} kN")
print(f"   D - B : konstan  {f(DD):>7} kN")
print("   Gaya lintang berubah tanda di D -> momen maksimum di D")

# ---- 3. MOMEN LENTUR (BMD) ----
MA = 0.0
MC = RA * x1
MD = RA * x2 - P1 * (x2 - x1)
MB = RA * L - P1 * (L - x1) - P2 * (L - x2)
judul("3. MOMEN LENTUR (BMD)")
print("   Dihitung dari kiri: momen yang melengkungkan balok ke bawah (+)")
print(f"   M_A = 0")
print(f"   M_C = RA.{f(x1,0)}")
print(f"       = {f(RA)} . {f(x1,0)}")
print(f"       = {f(MC,2)} kNm (+)")
print(f"   M_D = RA.{f(x2,0)} - P1.({f(x2,0)} - {f(x1,0)})")
print(f"       = {f(RA)} . {f(x2,0)} - {f(P1,1)} . {f(x2-x1,0)}")
print(f"       = {f(RA*x2)} - {f(P1*(x2-x1),1)}")
print(f"       = {f(MD)} kNm (+)")
print(f"   M_B = RA.{f(L,0)} - P1.{f(L-x1,0)} - P2.{f(L-x2,0)}")
print(f"       = {f(RA*L,0)} - {f(P1*(L-x1),0)} - {f(P2*(L-x2),0)}")
print(f"       = {f(MB,0)} -> {'OK' if abs(MB) < 1e-9 else 'TIDAK OK'}")

print("\n   Kontrol M_D dari sisi kanan:")
print(f"   M_D = RB.{f(L-x2,0)} = {f(RB)} . {f(L-x2,0)} = {f(RB*(L-x2))} kNm "
      f"-> {'cocok' if abs(RB*(L-x2)-MD) < 1e-9 else 'TIDAK cocok'}")
print(f"\n   Momen maksimum : M_maks = M_D = {f(MD)} kNm di x = {f(x2,0)} m dari A")
print("   Karena beban terpusat, garis momen berupa garis lurus miring")
print("   di antara titik-titik beban.")

# ---- 4. KONTROL LUAS SFD ----
luas_pos = DA * x1 + DC * (x2 - x1)
luas_neg = abs(DD) * (L - x2)
judul("4. KONTROL TAMBAHAN: LUAS BIDANG SFD")
print("   Luas bidang D (+) harus sama dengan luas bidang D (-)")
print(f"   Luas (+) = {f(DA)}.{f(x1,0)} + {f(DC)}.{f(x2-x1,0)} "
      f"= {f(DA*x1,2)} + {f(DC*(x2-x1))} = {f(luas_pos)}")
print(f"   Luas (-) = {f(abs(DD))}.{f(L-x2,0)} = {f(luas_neg)}")
print(f"   -> {'sama, OK' if abs(luas_pos-luas_neg) < 1e-9 else 'TIDAK sama'}"
      f" (dan sama dengan M_D = {f(MD)} kNm)")

# ---- 5. RINGKASAN ----
judul("5. RINGKASAN HASIL")
print(f"   RA              = {f(RA)} kN")
print(f"   RB              = {f(RB)} kN")
print(f"   D_maks          = {f(DA)} kN")
print(f"   M_C             = {f(MC,2)} kNm")
print(f"   M_D (= M_maks)  = {f(MD)} kNm")
print("\n   CATATAN: buku (hal. 62-63) menulis M_D = 4,975 kNm dan jarak D-B = 1 m.")
print("   Hitungan yang benar: M_D = 4,875 kNm dan jarak D-B = 3 m (2+3+3 = 8 m).")
print("=" * 64)

# ------------------------------------------------------------------
# DATA UNTUK GRAFIK
# ------------------------------------------------------------------
xs = np.linspace(0, L, 801)


def moment(x):
    m = RA * x
    for _, xp, P in loads:
        if x > xp:
            m -= P * (x - xp)
    return m


M = np.array([moment(x) for x in xs])
xs_v = [0, x1, x1, x2, x2, L]
V_v = [DA, DA, DC, DC, DD, DD]

# ------------------------------------------------------------------
# GAMBAR
# ------------------------------------------------------------------
fig, (ax0, ax1, ax2) = plt.subplots(
    3, 1, figsize=(11, 12.5), sharex=True,
    gridspec_kw={"height_ratios": [1.3, 1, 1]})
fig.suptitle(JUDUL, fontsize=15, fontweight="bold")

# ---------- (a) GAMBAR STATIKA ----------
ax0.set_title("Gambar Statika - Balok Tumpuan Sederhana dengan 2 Beban Terpusat",
              fontweight="bold")
ax0.plot([0, L], [0, 0], color="black", lw=6, solid_capstyle="butt")

ax0.add_patch(Polygon([[0, -0.05], [-0.3, -0.7], [0.3, -0.7]],
                      closed=True, fc="white", ec="black", lw=1.5))
ax0.plot([-0.5, 0.5], [-0.7, -0.7], color="black", lw=2)
ax0.add_patch(Polygon([[L, -0.05], [L - 0.3, -0.62], [L + 0.3, -0.62]],
                      closed=True, fc="white", ec="black", lw=1.5))
for dx in (-0.12, 0.12):
    ax0.add_patch(Circle((L + dx, -0.72), 0.10, fc="white", ec="black", lw=1.2))
ax0.plot([L - 0.5, L + 0.5], [-0.84, -0.84], color="black", lw=2)

for nama, xp, P in loads:
    ax0.annotate("", xy=(xp, 0.12), xytext=(xp, 1.9),
                 arrowprops=dict(arrowstyle="-|>", color="red", lw=2.2))
    ax0.text(xp, 2.0, f"{nama} = {f(P,1)} kN", ha="center", color="red",
             fontweight="bold")

for xr, val, nm in ((0, RA, "RA"), (L, RB, "RB")):
    ax0.annotate("", xy=(xr, -0.95), xytext=(xr, -1.9),
                 arrowprops=dict(arrowstyle="-|>", color="green", lw=2.2))
    ax0.text(xr + (0.15 if xr == 0 else -0.15), -2.15, f"{nm} = {f(val)} kN",
             ha="left" if xr == 0 else "right", color="green",
             fontweight="bold")

for nm, xp in titik.items():
    if nm in ("C", "D"):
        ax0.text(xp + 0.12, 0.45, nm, ha="left", fontweight="bold")
    else:
        ax0.text(xp, 0.35, nm, ha="center", fontweight="bold")


def dim(xa, xb, y, txt):
    ax0.annotate("", xy=(xa, y), xytext=(xb, y),
                 arrowprops=dict(arrowstyle="<->", lw=1.2))
    ax0.text((xa + xb) / 2, y - 0.38, txt, ha="center", fontsize=10)


dim(0, x1, -2.9, f"{f(x1,0)} m")
dim(x1, x2, -2.9, f"{f(x2-x1,0)} m")
dim(x2, L, -2.9, f"{f(L-x2,0)} m")
dim(0, L, -3.7, f"L = {f(L,0)} m")
ax0.text(-0.9, -0.4, "Sendi", fontsize=9, ha="center")
ax0.text(L + 0.95, -0.4, "Rol", fontsize=9, ha="center")
ax0.set_ylim(-4.3, 2.7)
ax0.axis("off")

# ---------- (b) SFD ----------
ax1.set_title("Shear Force Diagram (SFD) - Gaya Lintang", fontweight="bold")
ax1.fill_between(xs_v, V_v, 0, where=np.array(V_v) >= 0,
                 color="tab:blue", alpha=0.35)
ax1.fill_between(xs_v, V_v, 0, where=np.array(V_v) < 0,
                 color="tab:red", alpha=0.35)
ax1.plot(xs_v, V_v, color="black", lw=2)
ax1.plot([0, 0], [0, DA], color="black", lw=2)
ax1.plot([L, L], [DD, 0], color="black", lw=2)
ax1.axhline(0, color="black", lw=1)
for xp, val in ((0.05, DA), (x1 + 0.05, DC), (x2 + 0.05, DD)):
    ax1.text(xp, val + (0.12 if val > 0 else -0.28), f"{f(val)} kN",
             ha="left", fontweight="bold")
ax1.text(x1 / 2, DA / 2, "(+)", ha="center", fontsize=14)
ax1.text((x1 + x2) / 2, DC / 2, "(+)", ha="center", fontsize=14)
ax1.text((x2 + L) / 2, DD / 2, "(-)", ha="center", fontsize=14)
ax1.set_ylabel("D (kN)")
ax1.set_ylim(-2.4, 2.5)
ax1.grid(alpha=0.3)

# ---------- (c) BMD ----------
ax2.set_title("Bending Moment Diagram (BMD) - Momen Lentur", fontweight="bold")
ax2.fill_between(xs, M, 0, color="tab:green", alpha=0.35)
ax2.plot(xs, M, color="black", lw=2)
ax2.axhline(0, color="black", lw=1)
ax2.invert_yaxis()
for xp, val, nm in ((x1, MC, "C"), (x2, MD, "D")):
    ax2.plot(xp, val, "ko")
    ax2.text(xp, val + 0.55, f"M{nm} = {f(val)} kNm",
             ha="center", fontweight="bold")
ax2.text(0, -0.35, "MA = 0", ha="center", fontweight="bold")
ax2.text(L, -0.35, "MB = 0", ha="center", fontweight="bold")
ax2.set_ylabel("M (kNm)  [positif ke bawah]")
ax2.set_xlabel("x (m)")
ax2.set_ylim(6.0, -0.9)
ax2.grid(alpha=0.3)
ax2.set_xlim(-1.2, L + 1.2)
ax2.set_xticks([0, x1, x2, L])
ax2.set_xticklabels([f"A\n{f(0,0)}", f"C\n{f(x1,0)}", f"D\n{f(x2,0)}", f"B\n{f(L,0)}"])

plt.tight_layout(rect=(0, 0, 1, 0.97))
plt.savefig("hasil_sfd_bmd.png", dpi=200)
print("\nGambar disimpan sebagai: hasil_sfd_bmd.png")
plt.show()
