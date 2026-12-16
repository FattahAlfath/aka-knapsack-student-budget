import os
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "01_Core")))

from validator import validate_knapsack_input
from iterative import solve_knapsack_iterative
from recursive import solve_knapsack_recursive

UNIT_RUPIAH = 10_000


def run_case_study():
    print("=" * 65)
    print("STUDI KASUS: OPTIMASI ALOKASI UANG BULANAN MAHASISWA (B = 150)")
    print("=" * 65)

    budget = 150  # Rp 1.500.000
    items = [
        ("Konsumsi: Paket Katering Makan 30 Hari", 60, 95),
        ("Konsumsi: Bahan Masak & Galon Air", 25, 80),
        ("Pendidikan: Kuota Internet 50GB & Cloud", 15, 90),
        ("Pendidikan: Buku Referensi & Print Tugas", 20, 85),
        ("Transportasi: Bensin / Commuter Bulanan", 20, 82),
        ("Dana Darurat: Alokasi Rekening Terpisah", 25, 78),
        ("Tabungan: Reksadana Pasar Uang", 30, 75),
        ("Pribadi: Perlengkapan Mandi & Skincare", 15, 65),
        ("Pribadi: Olahraga Badminton Mingguan", 12, 60),
        ("Tambahan: Langganan Hiburan & Kopi", 18, 40),
    ]

    names = [item[0] for item in items]
    costs = [item[1] for item in items]
    values = [item[2] for item in items]

    validate_knapsack_input(budget, costs, values)

    val_iter, idx_iter = solve_knapsack_iterative(budget, costs, values)
    val_rec, idx_rec = solve_knapsack_recursive(budget, costs, values)

    assert val_iter == val_rec, "Ketidaksesuaian hasil antara Iteratif dan Rekursif!"

    total_cost = sum(costs[i] for i in idx_iter)
    print(f"Anggaran Tersedia : {budget} unit (Rp {budget * UNIT_RUPIAH:,})")
    print(f"Total Terpakai    : {total_cost} unit (Rp {total_cost * UNIT_RUPIAH:,})")
    print(f"Sisa Anggaran     : {budget - total_cost} unit (Rp {(budget - total_cost) * UNIT_RUPIAH:,})")
    print(f"Total Manfaat (Z*): {val_iter} (Validasi Iter == Rek: LOLOS)\n")

    print("Pos Pengeluaran Terpilih:")
    for i in idx_iter:
        print(f"  [x] {names[i]} | Biaya: Rp {costs[i] * UNIT_RUPIAH:,} | Manfaat: {values[i]}")


def run_interactive_app():
    print("\n" + "=" * 65)
    print("MODE INTERAKTIF: SIMULASI ALOKASI ANGGARAN MAHASISWA")
    print("=" * 65)
    try:
        rupiah_budget = int(input("Masukkan total uang bulanan Anda (Rp): "))
        budget = rupiah_budget // UNIT_RUPIAH
        n = int(input("Masukkan jumlah kandidat pos pengeluaran: "))

        names, costs, values = [], [], []
        for i in range(n):
            print(f"\n--- Pos Pengeluaran ke-{i + 1} ---")
            nama = input("Nama kebutuhan (misal: Katering / Kuota): ")
            biaya_rp = int(input("Estimasi biaya (Rp): "))
            manfaat = int(input("Skor urgensi/manfaat (1 - 100): "))

            names.append(nama)
            costs.append(max(1, biaya_rp // UNIT_RUPIAH))
            values.append(manfaat)

        validate_knapsack_input(budget, costs, values)
        val_iter, selected = solve_knapsack_iterative(budget, costs, values)
        val_rec, _ = solve_knapsack_recursive(budget, costs, values)
        assert val_iter == val_rec

        total_unit = sum(costs[i] for i in selected)
        print("\n" + "-" * 65)
        print(f"HASIL REKOMENDASI OPTIMAL (Skor Manfaat Total: {val_iter})")
        print(f"Total Alokasi: Rp {total_unit * UNIT_RUPIAH:,} dari Rp {budget * UNIT_RUPIAH:,}")
        for i in selected:
            print(f"  -> {names[i]} (Rp {costs[i] * UNIT_RUPIAH:,} | Skor: {values[i]})")
    except ValueError as e:
        print(f"Input tidak valid: {e}")


if __name__ == "__main__":
    run_case_study()
    pilihan = input("\nIngin mencoba input anggaran Anda sendiri? (y/n): ").strip().lower()
    if pilihan == "y":
        run_interactive_app()