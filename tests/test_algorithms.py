from src.algorithms import brute_force_knapsack, greedy_knapsack, dp_knapsack
from src.cost import total_value, is_feasible

ITEMS = [
    {"id": 0, "weight": 5, "value": 10},
    {"id": 1, "weight": 4, "value": 40},
    {"id": 2, "weight": 6, "value": 30},
    {"id": 3, "weight": 3, "value": 50},
]


def test_known_answer():
    assert dp_knapsack(ITEMS, 10) == [1, 3]
    assert brute_force_knapsack(ITEMS, 10) == ([1, 3], 90)
    assert greedy_knapsack(ITEMS, 10) == [1, 3]


def test_capacity_zero():
    assert dp_knapsack(ITEMS, 0) == []
    assert greedy_knapsack(ITEMS, 0) == []


def test_item_heavier_than_capacity():
    items = [{"id": 0, "weight": 10, "value": 99}]
    assert dp_knapsack(items, 5) == []
    assert greedy_knapsack(items, 5) == []


def test_all_items_fit():
    assert dp_knapsack(ITEMS, 100) == [0, 1, 2, 3]
    assert greedy_knapsack(ITEMS, 100) == [0, 1, 2, 3]


def test_greedy_does_not_stop_at_first_misfit():
    items = [{"id": 0, "weight": 9, "value": 90},
             {"id": 1, "weight": 5, "value": 40},
             {"id": 2, "weight": 1, "value": 5}]
    chosen = greedy_knapsack(items, 10)
    assert is_feasible(items, 10, chosen)
    assert 2 in chosen