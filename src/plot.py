import matplotlib.pyplot as plt

from src.cost import total_value, total_weight, is_feasible


def plot_knapsack(items, capacity, chosen, title="", save_as=None):
    ok = is_feasible(items, capacity, chosen)
    val = total_value(items, chosen)
    wt = total_weight(items, chosen)
    chosen = set(chosen)

    for i, it in enumerate(items):
        picked = i in chosen
        plt.scatter(it["weight"], it["value"],
                    c="tab:green" if picked else "lightgray",
                    edgecolors="black", s=80)
        plt.annotate(str(i), (it["weight"], it["value"]),
                     textcoords="offset points", xytext=(5, 5))
    plt.xlabel("Weight (kg)")
    plt.ylabel("Value")
    plt.title(f"{title}\nvalue={val}  weight={wt}/{capacity}  "
              f"{'VALID' if ok else 'INVALID'}")
    if save_as:
                plt.savefig(save_as, dpi=150)
    plt.show()