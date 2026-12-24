# 518. Coin Change II

## Problem

- [518. Coin Change II](https://leetcode.com/problems/coin-change-ii)

## Solution

### 1. Bottom-up Dynamic Programming (Tabulation)

```Python
class Solution:
    def change(self, amount: int, coins: list[int]) -> int:
        dp = [0] * (amount + 1)
        dp[0] = 1

        for coin in coins:
            for i in range(coin, amount+1):
                dp[i] += dp[i-coin]

        return dp[amount]

```

> N refers the number of coins.

- Time complexity is O(N\*amount).
- Space complexity is O(amount).
