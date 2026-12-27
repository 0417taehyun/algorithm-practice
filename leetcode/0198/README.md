# 198. House Robber

## Problem

- [198. House Robber](https://leetcode.com/problems/house-robber)

## Solution

### 1. Bottom-up Dynamic Programming (Tabulation)

```Python
class Solution:
    def rob(self, nums: list[int]) -> int:
        n = len(nums)
        if n <= 1:
            return nums[0]

        dp = [0] * n
        dp[0] = nums[0]
        dp[1] = max(nums[0], nums[1])

        for idx in range(2, n):
            dp[idx] = max(dp[idx-1], dp[idx-2]+nums[idx])

        return dp[-1]

```

- Time complexity is O(N).
- Space complexity is O(N).

### 2. Dynamic Programming with Space Optimization

```Python
class Solution:
    def rob(self, nums: list[int]) -> int:
        prevprev, prev = 0, 0
        for num in nums:
            prevprev, prev = prev, max(prev, prevprev+num)
        return prev

```

- Time complexity is O(N).
- Space complexity is O(1).
