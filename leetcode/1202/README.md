# 1202. Smallest String With Swaps

## Problem

- [1202. Smallest String With Swaps](https://leetcode.com/problems/smallest-string-with-swaps)

## Solution

### 1.

```Python
class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        visited = set()
        graph = [[] for _ in range(n)]
        for a, b in pairs:
            graph[a].append(b)
            graph[b].append(a)


        def dfs(node: int, indicies: List[int]) -> List[int]:
            visited.add(node)
            indicies.append(node)

            for neighborhood in graph[node]:
                if neighborhood in visited:
                    continue
                dfs(node=neighborhood, indicies=indicies)


        answer = [""] * n
        for node in range(n):
            if node in visited:
                continue

            indicies = []
            dfs(node=node, indicies=indicies)

            indicies.sort()
            characters = sorted([s[idx] for idx in indicies])
            for idx, character in zip(indicies, characters):
                answer[idx] = character

        return "".join(answer)

```

> E refers the number of edges and V refers the number of vertices.

- Time complexity is O(E + VlogV).
- Space complexity is O(E + V).
