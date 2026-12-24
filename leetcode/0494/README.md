# 494. Target Sum

## Problem

- [494. Target Sum](https://leetcode.com/problems/target-sum)

## Solution

### 1. Bottom-up Dynamic Programming (Tabulation)

```Python
class Solution:
    def findTargetSumWays(self, nums: list[int], target: int) -> int:
        """
        We can convert each number to positive or negative
            - P: Sum of the numbers that will be converted by positive numbers
            - N: Sum of the numbers that will be converted by negative numbers

        (P - N) = target and (P + N) = sum(nums)
        So, (P - N) + (P + N) = 2*P = target + sum(nums)
        So, P = (target + sum(nums)) / 2

        Since P refers the sum of the numbers that will be converted by positive numbers, P > =0
        So, target + sum(nums) / 2 should be >= 0

        Also, P refers the natural number because it is the sum of the numbers
        So, target + sum(nums) % 2 should be  == 0
        """

        total = sum(nums)
        if (total + target) < 0 or (total + target) % 2 != 0:
            return 0

        bound = (total + target) // 2

        # dp refers the number of combination that can make N
        dp = [0] * (bound + 1)
        dp[0] = 1

        for num in nums:
            for idx in range(bound, num-1, -1):
                dp[idx] += dp[idx-num]

        return dp[bound]

```

> M refers ((sum(nums) + target) // 2).

- Time complexity is O(N\*M).
- Space complexity is O(M).
