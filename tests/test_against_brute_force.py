import random

from src.algorithms import brute_force_knapsack, dp_knapsack, greedy_knapsack
from src.cost import is_feasible, total_value


def random_instance(rng, n):
    items = [{"id": i, "weight": rng.randint(1, 20), "value": rng.randint(1, 50)}
             for i in range(n)]
    capacity = sum(it["weight"] for it in items) // 2
    return items, capacity


def test_dp_matches_brute_force():
    rng = random.Random(1)
    for _ in range(100):
        items, capacity = random_instance(rng, rng.randint(1, 12))
        chosen = dp_knapsack(items, capacity)
        assert is_feasible(items, capacity, chosen)
        _, best = brute_force_knapsack(items, capacity)
        assert total_value(items, chosen) == best


def test_greedy_feasible_and_never_better_than_optimum():
    rng = random.Random(2)
    for _ in range(100):
        items, capacity = random_instance(rng, rng.randint(1, 12))
        chosen = greedy_knapsack(items, capacity)
        assert is_feasible(items, capacity, chosen)
        _, best = brute_force_knapsack(items, capacity)
        assert total_value(items, chosen) <= best