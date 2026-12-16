from typing import List, Tuple
import random


def validate_knapsack_input(budget: int, costs: List[int], values: List[int]) -> None:
    if not isinstance(budget, int) or budget < 0:
        raise ValueError("Budget (B) harus berupa bilangan bulat non-negatif.")
    if len(costs) != len(values):
        raise ValueError("Panjang array biaya (costs) dan manfaat (values) harus sama.")
    if len(costs) == 0:
        raise ValueError("Daftar item kebutuhan (n) tidak boleh kosong.")
    for idx, (c, v) in enumerate(zip(costs, values)):
        if not isinstance(c, int) or c <= 0:
            raise ValueError(f"Biaya item ke-{idx+1} harus integer positif.")
        if not isinstance(v, int) or v <= 0:
            raise ValueError(f"Nilai manfaat item ke-{idx+1} harus integer positif.")


def generate_student_budget_dataset(n: int, seed: int = 42) -> Tuple[int, List[int], List[int], List[str]]:
    rng = random.Random(seed + n)
    categories = ["Konsumsi", "Transportasi", "Pendidikan", "Tabungan", "Dana Darurat", "Pribadi"]
    costs = [rng.randint(2, 35) for _ in range(n)]
    values = [rng.randint(10, 100) for _ in range(n)]
    labels = [f"{categories[i % len(categories)]}_Item_{i+1}" for i in range(n)]
    budget = max(50, int(sum(costs) * 0.45))
    return budget, costs, values, labels