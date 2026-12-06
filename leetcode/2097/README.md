# 2097. Valid Arrangement of Pairs

## Problem

- [2097. Valid Arrangement of Pairs](https://leetcode.com/problems/valid-arrangement-of-pairs)

## Solution

### 1. Eulerian Path and Hierholzer's Algorithm

```Python
class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        graph = {}
        degrees = {}
        for start, end in pairs:
            if start not in graph:
                graph[start] = []
            graph[start].append(end)
            degrees[start] = degrees.get(start,0) + 1
            degrees[end] = degrees.get(end,0) - 1

        start_node = pairs[0][0]
        for node, degree in degrees.items():
            if degree == 1:
                start_node = node
                break

        path = []
        stack = [start_node]
        while stack:
            node = stack[-1]
            if graph.get(node):
                stack.append(graph[node].pop())
            else:
                path.append(stack.pop())

        path.reverse()
        return [[start, end] for start, end in zip(path, path[1:])]

```

> V refers verticies and E refers edges.

- Time complexity is O(V+E).
- Space complexity is O(V+E).
