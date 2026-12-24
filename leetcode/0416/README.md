# 416. Partition Equal Subset Sum

## Problem

- [416. Partition Equal Subset Sum](https://leetcode.com/problems/partition-equal-subset-sum)

## Solution

### 1. Bottom-up Dynamic Programming (Tabulation)

```Python
class Solution:
    def canPartition(self, nums: list[int]) -> bool:
        total = sum(nums)
        if total % 2 != 0:
            return False

        target = total // 2
        dp = [False] * (target + 1)
        dp[0] = True

        for num in nums:
            for idx in range(target, num-1, -1):
                dp[idx] = dp[idx] or dp[idx-num]

        return dp[target]

```

> M refers the half of total sum of nums.

- Time complexity is O(N\*M).
- Space complexity is O(M).
