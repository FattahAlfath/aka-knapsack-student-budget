from typing import List, Tuple


def solve_knapsack_iterative(budget: int, costs: List[int], values: List[int]) -> Tuple[int, List[int]]:
    n = len(costs)
    dp = [[0] * (budget + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        c_i = costs[i - 1]
        v_i = values[i - 1]
        prev_row = dp[i - 1]
        curr_row = dp[i]
        for w in range(budget + 1):
            if c_i <= w:
                include_val = v_i + prev_row[w - c_i]
                exclude_val = prev_row[w]
                curr_row[w] = include_val if include_val > exclude_val else exclude_val
            else:
                curr_row[w] = prev_row[w]

    selected_indices = []
    w = budget
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            selected_indices.append(i - 1)
            w -= costs[i - 1]
    selected_indices.reverse()

    return dp[n][budget], selected_indices