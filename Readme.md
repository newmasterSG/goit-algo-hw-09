## Description
We work with the following coin denominations: `[50, 25, 10, 5, 2, 1]`.  
The task is to implement two algorithms for giving change:
- `find_coins_greedy(amount)` — a greedy algorithm (always takes the largest possible coin first).
- `find_min_coins(amount)` — a dynamic programming algorithm (finds the minimum number of coins required).

## Example
For `amount = 113`:
- The greedy algorithm may return `{50: 2, 10: 1, 2: 1, 1: 1}`
- The dynamic programming algorithm returns the minimum number of coins  
  (for this coin set the result is the same, but DP guarantees optimality)