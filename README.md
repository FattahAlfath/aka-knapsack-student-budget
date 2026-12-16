# Optimasi Alokasi Uang Bulanan Mahasiswa (0/1 Knapsack Problem)
**Tugas Besar Mata Kuliah CAK2BAB2 – Analisis Kompleksitas Algoritma**  
Program Studi S1 Informatika, Fakultas Informatika, Telkom University (2026)

## Identitas Penyusun
* **Nama:** Abdul Fattah
* **NIM:** 103042500023
* **Kelas:** IF-49-02-PJJ
* **Dosen Pengampu:** Izzatul Ummah, S.T., M.T.

## Deskripsi Proyek
Perbandingan kinerja paradigma **Iteratif (Bottom-Up Dynamic Programming)** dan **Rekursif (Top-Down Memoized Recursion)** dalam menyelesaikan optimasi kombinasi alokasi uang bulanan mahasiswa berbasis model **0/1 Knapsack Problem**.

## Struktur Direktori
* `01_Core/`: Modul validasi (`validator.py`), algoritma iteratif (`iterative.py`), dan algoritma rekursif (`recursive.py`).
* `02_App/`: Aplikasi CLI untuk validasi studi kasus ($B = 150$) dan simulasi interaktif (`main.py`).
* `03_Benchmark/`: Skrip pengukuran running time 11 ukuran input x 15 trials (`benchmark.py`), dataset `.csv`, dan ringkasan `.xlsx`.
* `04_Visualization/`: Skrip pembangkit grafik perbandingan 300 DPI (`visualize.py`).

## Cara Menjalankan
```bash
pip install -r requirements.txt
python 02_App/main.py
python 03_Benchmark/benchmark.py
python 04_Visualization/visualize.py