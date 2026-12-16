# 1992. Find All Groups of Farmland

## Problem

- [1992. Find All Groups of Farmland](https://leetcode.com/problems/find-all-groups-of-farmland)

## Solution

### 1. Breadth-First Search

```Python
class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        answer = []
        m, n = len(land), len(land[0])
        visited = set()
        for row in range(m):
            for column in range(n):
                if land[row][column] == 1 and (row, column) not in visited:
                    visited.add((row, column))

                    group = [row, column]
                    queue = deque()
                    queue.append((row, column))
                    while queue:
                        current_row, current_column = queue.popleft()
                        if (
                            current_row + 1 < m
                            and land[current_row+1][current_column] == 1
                            and (current_row+1, current_column) not in visited
                        ):
                            visited.add((current_row+1, current_column))
                            queue.append((current_row+1, current_column))

                        if (
                            current_column + 1 < n
                            and land[current_row][current_column+1] == 1
                            and (current_row, current_column+1) not in visited
                        ):
                            visited.add((current_row, current_column+1))
                            queue.append((current_row, current_column+1))

                    group.append(current_row)
                    group.append(current_column)
                    answer.append(group)

        return answer

```

- Time complexity is O(N\*M).
- Space complexity is O(N\*M).

### 2. Greedy

```Python
class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        answer = []
        m, n = len(land), len(land[0])
        for row in range(m):
            for column in range(n):
                if land[row][column] == 1:
                    x, y = row, column
                    while x < m and land[x][column] == 1:
                        y = column
                        while y < n and land[x][y] == 1:
                            land[x][y] = 0
                            y += 1
                        x += 1
                    answer.append([row, column, x-1, y-1])
        return answer

```

- Time complexity is O(N\*M).
- Space complexity is O(1).
