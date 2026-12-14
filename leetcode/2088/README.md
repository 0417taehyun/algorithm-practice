# 2088. Count Fertile Pyramids in a Land

## Problem

- [2088. Count Fertile Pyramids in a Land](https://leetcode.com/problems/count-fertile-pyramids-in-a-land)

## Solution

### 1. Dynamic Programming

```Python
class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        answer = 0
        m, n = len(grid), len(grid[0])

        # Store maximum pyramidal plot height for each cell
        dp = [[0] * n for _ in range(m)]

        # Pyramidal Plot
        for row in range(m-1, -1, -1):
            for column in range(n):
                # Barren
                if grid[row][column] == 0:
                    dp[row][column] = -1

                # Edge of the grid
                elif row == m-1 or column == 0 or column == n-1:
                    dp[row][column] = 0

                else:
                    dp[row][column] = 1 + min(dp[row+1][column-1], dp[row+1][column], dp[row+1][column+1])
                    answer += dp[row][column]

        # Inverse Pyramidal Plot
        for row in range(m):
            for column in range(n):
                # Barren
                if grid[row][column] == 0:
                    dp[row][column] = -1

                # Edge of the grid
                elif row == 0 or column == 0 or column == n-1:
                    dp[row][column] = 0

                else:
                    dp[row][column] = 1 + min(dp[row-1][column-1], dp[row-1][column], dp[row-1][column+1])
                    answer += dp[row][column]

        return answer
```

- Time complexity is O(N\*M).
- Space complexity is O(N\*m).
