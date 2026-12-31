# 1791. Find Center of Star Graph

## Problem

- [1791. Find Center of Star Graph](https://leetcode.com/problems/find-center-of-star-graph)

## Solution

### 1. Simulation

```Python
class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        ingredients = {}
        for u, v in edges:
            ingredients[u] = ingredients.get(u, 0) + 1
            ingredients[v] = ingredients.get(v, 0) + 1

        n = len(ingredients.keys())
        for node, ingredient in ingredients.items():
            if ingredient == (n - 1):
                return node

```

- Time complexity is O(N).
- Space complexity is O(N).

### 2. Greedy

```Python
class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        first, second = edges[0], edges[1]
        if first[0] in second:
            return first[0]
        return first[1]

```

- Time complexity is O(1).
- Space complexity is O(1).
