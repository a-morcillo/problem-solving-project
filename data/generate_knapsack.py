import json
import os
import random


def generate(n, seed, max_weight=100):
    rng = random.Random(seed)  # misma semilla -> mismos datos
    items = []
    for i in range(n):
        w = rng.randint(1, max_weight)
        v = w + rng.randint(1, 50)  # valor algo correlacionado con el peso
        items.append({"id": i, "weight": w, "value": v})
    capacity = sum(it["weight"] for it in items) // 2  # la mitad del peso total
    return {"name": f"knapsack-n{n}-s{seed}", "capacity": capacity, "items": items}


def save(instance, folder):
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, f"{instance['name']}.json")
    with open(path, "w") as f:
        json.dump(instance, f, indent=2)


if __name__ == "__main__":
    # pequeñas (se pueden comprobar con fuerza bruta)
    for n in (8, 15):
        save(generate(n, seed=42, max_weight=20), "data/small")
    # medianas (para los experimentos)
    for n in (100, 300, 1000):
        save(generate(n, seed=42), "data/medium")