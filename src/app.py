import argparse

from src.algorithms import brute_force_knapsack, dp_knapsack, greedy_knapsack
from src.cost import total_value
from src.model import load_instance
from src.plot import plot_knapsack


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("instance", help="path to a JSON instance")
    parser.add_argument("--algo", choices=["dp", "greedy", "brute"], default="dp")
    args = parser.parse_args()

    items, capacity = load_instance(args.instance)
    if args.algo == "dp":
        chosen = dp_knapsack(items, capacity)
    elif args.algo == "greedy":
        chosen = greedy_knapsack(items, capacity)
    else:
        chosen, _ = brute_force_knapsack(items, capacity)

    print("Chosen items:", chosen)
    print("Total value:", total_value(items, chosen))
    plot_knapsack(items, capacity, chosen, title=f"{args.algo} - {args.instance}")


if __name__ == "__main__":
    main()