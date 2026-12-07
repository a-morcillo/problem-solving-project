# Problem Solving Proyect: Parcel selection for delivery vans (0/1 knapsack)
Ana Morcillo Abellán

## Scenarios ->
- 1. E-commerce courier:
Several hundred parcels wait in a depot each morning and a van can carry only a limited payload. Express parcels pay more than standard ones. Choose the parcels that maximize revenue without exceeding thepayload.
(Parcel = item, weight = kg, value = revenue (EUR), capacity = van payload.)

- 2. Refrigerated food truck:
A distributor has more pallets ready than a refrigerated truck can carry. Each pallet has a weight and a priority value.Choose the pallets that maximize total priority within the trucks weight limit.
(Pallet = item, weight = kg, value = priority score, capacity = truck payload.)

Only the weight limit is used, one vehicle at a time, no route planning. Data are generated, not real.


## Application->
Desktop application in Python 3 with matplotlib(plots) and pytest. The algorithms are plain functions and do not depend on the interface("src/app.py").


## Data->
JSON instance: {"name", "capacity", "items": [{"id", "weight", "value"}]}
Solution: list of chosen item ids

- data/small/: 3 instances (4, 8 and 15 items). "knapsack-small-01.json" is hand-made, its optimum is items [1, 3]
- data/medium/: 3 instances (100, 300 and 1000 items), generated with seed 42.


## Algorithm->
### Dynamic programming for the 0/1 knapsack (exact) 
(Using the brute force, small instances and heuristic (greedy by value/weight ratio))

-Idea:build a table with the best value reachable for every capacity using the first i parcels. Each parcel is either skipped or taken, and the table keeps the better option. The last cell is the optimal value,and going back through the table gives the chosen parcels.

-Steps:
1. "dp[0][c] = 0" for every capacity c.
2. For each item i and capacity c: if w_i > c, dp[i][c] = dp[i-1][c]
   else dp[i][c] = max(dp[i-1][c], dp[i-1][c-w_i] + v_i)
3. Optimal value = dp[n][W], go back from (n, W) to recover the items

- Input/output:
Instance JSON. List of chosen ids and total value out

- Strengths/weaknesses:
It guarantees the optimum and is fast for hundreds of items, but needs integer weights and gets heavy if the capacity is very large. Greedy is faster but not always optimal.

- Why it fits:
Weights are integers (kg), the decision is repeated daily, and an exact answer in seconds is realistic for these sizes.



## Cost function->
"src/cost.py"
- "total_value"-> maximize 
- "total_weight" and "is_feasible" ->validate ids, no repeated item, weight <= capacity.

"tests/test_cost.py" 
Checks the hand-calculated case

## Tests -> 
"python -m pytest" running:
- "test_cost.py": cost function and feasibility against hand-calculated values
- "test_algorithms.py". known answer, edge cases and greedy not stopping at the first misfit
- "test_against_brute_force.py": 100 random instances compared with brute force

## Results on small instances->
- Dynamic programming: matched brute force in 100/100 random small instances as expected for an exact algorithm.
- Greedy: always returned a feasible solution and found the optimum in 57/100 random small instances, with an average gap of 1.92% to the optimum ("python -m src.compare_small").