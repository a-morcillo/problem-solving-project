from src.cost import total_value, total_weight, is_feasible

ITEMS = [
    {"id": 0, "weight": 5, "value": 10},
    {"id": 1, "weight": 4, "value": 40},
    {"id": 2, "weight": 6, "value": 30},
    {"id": 3, "weight": 3, "value": 50},
]
CAPACITY = 10


def test_known_value():
    assert total_value(ITEMS, [1, 3]) == 90


def test_known_weight():
    assert total_weight(ITEMS, [1, 3]) == 7


def test_feasible():
    assert is_feasible(ITEMS, CAPACITY, [1, 3])


def test_too_heavy():
    assert not is_feasible(ITEMS, CAPACITY, [0, 1, 3])  # peso 12


def test_repeated_item():
    assert not is_feasible(ITEMS, CAPACITY, [1, 1])