# 1464. Maximum Product of Two Elements in an Array

## Problem

- [1464. Maximum Product of Two Elements in an Array](https://leetcode.com/problems/maximum-product-of-two-elements-in-an-array)

## Solution

### 1. Greedy

```Python
class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        max1, max2 = 0, 0
        for num in nums:
            if (num-1) > max1:
                max1, max2 = num-1, max1
            elif (num-1) > max2:
                max2 = num-1

        return max1 * max2

```

- Time complexity is O(N).
- Space complexity is O(1).
