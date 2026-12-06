# 332. Reconstruct Itinerary

## Problem

- [332. Reconstruct Itinerary](https://leetcode.com/problems/reconstruct-itinerary)

## Solution

### 1. Hierholzer's Algorithm

```Python
class Solution:
    def findItinerary(self, tickets: list[list[str]]) -> list[str]:
        graph = {}
        for start, end in tickets:
            if start not in graph:
                graph[start] = []
            graph[start].append(end)

        for start in graph.keys():
            graph[start].sort(reverse=True)

        path = []
        stack = ["JFK"]
        while stack:
            node = stack[-1]
            if graph.get(node):
                stack.append(graph[node].pop())
            else:
                path.append(stack.pop())

        path.reverse()
        return path

```

> V refers verticies and E refers edges.

- Time complexity is O(V+E).
- Space complexity is O(V+E).
