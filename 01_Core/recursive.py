import sys
from typing import List, Tuple


def solve_knapsack_recursive(budget: int, costs: List[int], values: List[int]) -> Tuple[int, List[int]]:
    n = len(costs)
    required_limit = max(sys.getrecursionlimit(), n + 500)
    if sys.getrecursionlimit() < required_limit:
        sys.setrecursionlimit(required_limit)

    memo = [[-1] * (budget + 1) for _ in range(n + 1)]

    def _recurse(i: int, w: int) -> int:
        if i == 0 or w == 0:
            return 0
        if memo[i][w] != -1:
            return memo[i][w]

        c_i = costs[i - 1]
        v_i = values[i - 1]
        if c_i > w:
            res = _recurse(i - 1, w)
        else:
            include_val = v_i + _recurse(i - 1, w - c_i)
            exclude_val = _recurse(i - 1, w)
            res = include_val if include_val > exclude_val else exclude_val

        memo[i][w] = res
        return res

    max_utility = _recurse(n, budget)

    selected_indices = []
    w = budget
    for i in range(n, 0, -1):
        val_without = _recurse(i - 1, w) if memo[i - 1][w] == -1 else memo[i - 1][w]
        if memo[i][w] != val_without:
            selected_indices.append(i - 1)
            w -= costs[i - 1]
    selected_indices.reverse()

    return max_utility, selected_indices