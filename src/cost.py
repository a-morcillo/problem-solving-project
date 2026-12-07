def total_value(items, chosen):
    return sum(items[i]["value"] for i in chosen)


def total_weight(items, chosen):
    return sum(items[i]["weight"] for i in chosen)


def is_feasible(items, capacity, chosen):
    in_range = all(0 <= i < len(items) for i in chosen)
    no_repeats = len(set(chosen)) == len(chosen)
    return in_range and no_repeats and total_weight(items, chosen) <= capacity