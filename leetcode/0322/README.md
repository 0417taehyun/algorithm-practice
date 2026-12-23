# 322. Coin Change

## Problem

- [322. Coin Change](https://leetcode.com/problems/coin-change)

## Solution

### 1. Top-Down Dynamic Programming (Memoization)

```Python
class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        memo = [-1] * (amount + 1)


        def dfs(left: int) -> int:
            if left == 0:
                return 0

            if left < 0:
                return -1

            if memo[left] != -1:
                return memo[left]

            minimum_count = float("inf")
            for coin in coins:
                count = dfs(left=left-coin)
                if count != -1:
                    minimum_count = min(minimum_count, count+1)

            memo[left] = minimum_count

            if minimum_count == float("inf"):
                return -1

            return minimum_count


        return dfs(left=amount)

```

> N refers the amount.
> Since the maximum number of coins is 12, we can treat this complexity as constant.

- Time complexity is O(N).
- Space complexity is O(N).

### 2. Bottom-up Dynamic Programming (Tabulation)

```Python
class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        # Minimum number of coins when amount i
        dp = [float("inf")] * (amount + 1)
        dp[0] = 0

        for i in range(1, amount+1):
            for coin in coins:
                if i - coin >= 0:
                    dp[i] = min(dp[i], dp[i-coin]+1)

        if dp[amount] == float("inf"):
            return -1

        return dp[amount]

```

> N refers the amount.
> Since the maximum number of coins is 12, we can treat this complexity as constant.

- Time complexity is O(N).
- Space complexity is O(N).
