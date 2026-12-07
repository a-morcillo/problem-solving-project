from itertools import combinations

from src.cost import is_feasible, total_value


def brute_force_knapsack(items, capacity):
    """Referencia: prueba todos los subconjuntos. Solo para n <= 20."""
    best, best_val = [], 0
    for k in range(len(items) + 1):
        for chosen in combinations(range(len(items)), k):
            if is_feasible(items, capacity, chosen):
                val = total_value(items, chosen)
                if val > best_val:
                    best, best_val = list(chosen), val
    return best, best_val


def greedy_knapsack(items, capacity):
    """Baseline: por valor/peso. Sigue probando tras un ítem que no cabe."""
    order = sorted(range(len(items)),
                   key=lambda i: items[i]["value"] / max(items[i]["weight"], 1e-9),
                   reverse=True)
    chosen, weight = [], 0
    for i in order:
        if weight + items[i]["weight"] <= capacity:   # no usar break
            chosen.append(i)
            weight += items[i]["weight"]
    return sorted(chosen)


def dp_knapsack(items, capacity):
    """Algoritmo principal: programación dinámica (exacto)."""
    n = len(items)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        w, v = items[i - 1]["weight"], items[i - 1]["value"]
        for c in range(capacity + 1):
            dp[i][c] = dp[i - 1][c]
            if w <= c:
                dp[i][c] = max(dp[i][c], dp[i - 1][c - w] + v)
    chosen, c = [], capacity
    for i in range(n, 0, -1):             # reconstrucción hacia atrás
        if dp[i][c] != dp[i - 1][c]:
            chosen.append(i - 1)
            c -= items[i - 1]["weight"]
    return sorted(chosen)