import random

from src.algorithms import brute_force_knapsack, greedy_knapsack
from src.cost import total_value


def run(n_instances=100, seed=3):
    rng = random.Random(seed)
    optimal, gaps = 0, []
    for _ in range(n_instances):
        n = rng.randint(5, 15)
        items = [{"id": i, "weight": rng.randint(1, 20), "value": rng.randint(1, 50)}
                 for i in range(n)]
        cap = sum(it["weight"] for it in items) // 2
        _, best = brute_force_knapsack(items, cap)
        got = total_value(items, greedy_knapsack(items, cap))
        optimal += got == best
        gaps.append(100 * (best - got) / best if best else 0)
    print(f"Greedy found the optimum in {optimal}/{n_instances} instances")
    print(f"Average gap to the optimum: {sum(gaps) / len(gaps):.2f}%")


if __name__ == "__main__":
    run()