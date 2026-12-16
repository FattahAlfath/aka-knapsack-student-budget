import os
import sys
import time
import numpy as np
import pandas as pd

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.append(os.path.join(BASE_DIR, "01_Core"))

from validator import generate_student_budget_dataset
from iterative import solve_knapsack_iterative
from recursive import solve_knapsack_recursive

INPUT_SIZES = [10, 25, 50, 100, 150, 200, 300, 400, 500, 650, 800]
TRIALS = 15


def run_benchmark():
    raw_records = []
    summary_records = []

    print("Memulai benchmarking (11 ukuran input x 15 trials)...\n")

    for n in INPUT_SIZES:
        budget, costs, values, _ = generate_student_budget_dataset(n, seed=42)

        # Warm-up CPU & cache
        val_w_iter, _ = solve_knapsack_iterative(budget, costs, values)
        val_w_rec, _ = solve_knapsack_recursive(budget, costs, values)
        assert val_w_iter == val_w_rec, f"Assertion gagal pada n={n}"

        iter_times = []
        rec_times = []

        for trial in range(1, TRIALS + 1):
            t0 = time.perf_counter()
            v_i, _ = solve_knapsack_iterative(budget, costs, values)
            t1 = time.perf_counter()
            ms_iter = (t1 - t0) * 1000.0

            t2 = time.perf_counter()
            v_r, _ = solve_knapsack_recursive(budget, costs, values)
            t3 = time.perf_counter()
            ms_rec = (t3 - t2) * 1000.0

            assert v_i == v_r
            iter_times.append(ms_iter)
            rec_times.append(ms_rec)

            raw_records.append({
                "n": n,
                "B": budget,
                "n_x_B": n * budget,
                "trial": trial,
                "iter_ms": round(ms_iter, 4),
                "rec_ms": round(ms_rec, 4),
                "optimal_value": v_i,
            })

        med_i = float(np.median(iter_times))
        med_r = float(np.median(rec_times))
        ratio = med_r / med_i if med_i > 0 else 0.0

        summary_records.append({
            "n": n,
            "B": budget,
            "n * B": n * budget,
            "Median Iter (ms)": round(med_i, 4),
            "Min-Max Iter (ms)": f"{min(iter_times):.4f} - {max(iter_times):.4f}",
            "Median Rek (ms)": round(med_r, 4),
            "Min-Max Rek (ms)": f"{min(rec_times):.4f} - {max(rec_times):.4f}",
            "Rasio (Rek/Iter)": f"{ratio:.2f}x",
        })

        print(f"n={n:<4} | B={budget:<5} | Median Iter: {med_i:8.4f} ms | Median Rek: {med_r:8.4f} ms | Rasio: {ratio:.2f}x")

    out_dir = os.path.dirname(__file__)
    df_raw = pd.DataFrame(raw_records)
    df_summary = pd.DataFrame(summary_records)

    csv_path = os.path.join(out_dir, "benchmark_results.csv")
    xlsx_path = os.path.join(out_dir, "benchmark_summary.xlsx")

    df_raw.to_csv(csv_path, index=False)
    df_summary.to_excel(xlsx_path, index=False)

    print(f"\nSelesai! Hasil tersimpan di:\n- {csv_path}\n- {xlsx_path}")


if __name__ == "__main__":
    run_benchmark()