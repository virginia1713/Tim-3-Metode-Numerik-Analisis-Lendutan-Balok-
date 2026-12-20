# Tim-3-Metode-Numerik-Analisis-Lendutan-Balok-
Tugas Besar Metode Numerik (Tim 3) - Analisis dan simulasi numerik lendutan balok/gelagar sederhana menggunakan Python.
# Project Information
- **Project Title:** Analisis dan Simulasi Numerik Lendutan Balok Sederhana
- **Course:** Metode Numerik
- **Group Number:** 3
- **Project Description:** Tugas besar analisis dan simulasi numerik lendutan balok menggunakan Python.
## 2. Team Members
| Name | GitHub Username | Responsibility |
| :--- | :--- | :--- |
| Virginia Putri Gautama | @virginia1713 | Task 1 |
| Dwi Nafisah Anggraeni| @nafisaagr | Task 2 |
| Fahrozi Akmal Guchi | @FahroziAkmal | Task 3 |
| Ahmad Arya Negara | @arya-exe753 | Task 4 |
## 3. Project Progress
| Week | Activities | Status | Person in Charge |
| :--- | :--- | :--- | :--- |
| 1 | Project planning | Completed | All members |
| 2 | Penyusunan skenario, parameter dan justifikasi, asumsi, serta model matematis di README | Completed | All Members |
# Analisis Reaksi Tumpuan, SFD, dan BMD Balok Sederhana

Program ini dibuat untuk menghitung reaksi perletakan ($R_A$ dan $R_B$), gaya lintang (SFD), dan momen lentur (BMD) pada balok sederhana dengan beban terpusat, sekaligus memvisualisasikan grafiknya.

## Sumber Studi Kasus
* **Buku:** Mekanika Teknik untuk SMK/MAK Kelas X (Edisi 2013)
* **Bagian:** Gambar 48 & 49 (Contoh soal balok dengan dua beban terpusat)

## Cara Menjalankan Program
1. Pastikan Python sudah terinstal di komputer Anda.
2. Instal library yang dibutuhkan (jika ada, misalnya `numpy` dan `matplotlib`):
   ```bash
   pip install numpy matplotlib
   ```
3. Jalankan program melalui terminal/command prompt:
   ```bash
   python main.py
   ```

## Parameter Soal
* Beban terpusat: $P_1 = 1,5\text{ kN}$ dan $P_2 = 2\text{ kN}$
* Jarak: $A-C = 2\text{ m}$, $C-D = 3\text{ m}$, $D-B = 1\text{ m}$

## Hasil Output Program
![Grafik SFD dan BMD](images/hasil_grafik.png)

## Catatan Validasi
*(Di bagian ini nanti kamu bisa menuliskan perbandingan hasil kodingan dengan perhitungan manual di buku)*
## 4. Sumber Studi Kasus & Parameter Soal
* **Buku:** Mekanika Teknik untuk SMK/MAK Kelas X (Edisi 2013)
* **Bagian:** Gambar 48 & 49 (Contoh soal balok sederhana dengan dua beban terpusat)
* **Beban terpusat:** $P_1 = 1,5\text{ kN}$ (di titik C) dan $P_2 = 2\text{ kN}$ (di titik D)
* **Jarak:** $A-C = 2\text{ m}$, $C-D = 3\text{ m}$, $D-B = 1\text{ m}$ (Total bentang $L = 6\text{ m}$)

## 5. Cara Menjalankan Program
1. Pastikan Python sudah terinstal di komputer.
2. Instal library yang dibutuhkan:
   ```bash
   pip install numpy matplotlib
   ```
3. Jalankan program utama:
   ```bash
   python main.py
   ```

## 6. Catatan Validasi (Perbandingan dengan Buku)
Pada perhitungan manual di buku referensi terdapat dua salah cetak:
* **Panjang bentang ($L$):** Pada gambar tertulis $2 + 3 + 1 = 6\text{ m}$, tetapi di rumus buku tertulis $L = 8\text{ m}$. Dengan $L = 6\text{ m}$, hasil yang benar adalah $R_A = 1,333\text{ kN}$ dan $R_B = 2,167\text{ kN}$.
* **Momen $M_D$:** Di buku tertulis $1,875 \times 5 - 1,5 \times 3 = 4,975\text{ kNm}$, seharusnya hasil aritmatikanya adalah **$4,875\text{ kNm}$**.
* 
## 7. Hasil Output Program (SFD & BMD)
![Grafik SFD dan BMD](grafik_sfd_bmd.png)
## 7. Metode Numerik yang Digunakan
Proyek ini mengombinasikan **4 metode numerik** untuk menganalisis lendutan balok sederhana:
1. **Runge-Kutta Orde 4 (RK4):** Menyelesaikan persamaan diferensial biasa (ODE) lendutan balok $EI \frac{d^2y}{dx^2} = M(x)$.
2. **Metode Secant (*Shooting Method*):** Mencari akar persamaan untuk menentukan kemiringan awal $\theta_0 = y'(0)$ sehingga syarat batas ujung kanan $y(L) = 0$ terpenuhi.
3. **Integrasi Numerik (Simpson 1/3):** Memvalidasi kurva lendutan dari hasil integrasi sudut kemiringan $\theta(x)$.
4. **Diferensiasi Numerik (*Central Difference*):** Menentukan posisi lendutan maksimum di mana $\frac{dy}{dx} = 0$.

## 8. Hasil Grafik Lendutan Balok (Numerik vs Analitik)
![Grafik Lendutan Balok](grafik_lendutan_balok.png)
