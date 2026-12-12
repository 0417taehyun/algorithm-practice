# 3732. Maximum Product of Three Elements After One Replacement

## Problem

- [3732. Maximum Product of Three Elements After One Replacement](https://leetcode.com/problems/maximum-product-of-three-elements-after-one-replacement)

## Solution

### 1. Sort and Case Analysis

```Python
class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums.sort()
        return max(
            # Two negative numbers and one positive number
            nums[0] * nums[1] * 10**5,
            nums[0] * -10**5 * nums[-1],

            # One negative number and two postive numbers
            nums[0] * nums[-1] * -10**5,
            10**5 * nums[-1] * nums[-2],

            # Three positive numbers
            nums[-1] * nums[-2] * 10**5,

            # Three negative numbers
            nums[0] * nums[1] * 10**5
        )

```

- Time complexity is O(N\*logN).
- Space complexity is O(1).

### 2. Greedy

```Python
class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        max1, max2 = 0, 0
        for num in nums:
            if abs(num) > max2 and abs(num) > max1:
                max1, max2 = abs(num), max1
            elif abs(num) > max2:
                max2 = abs(num)

        return max1 * max2 * 10**5

```

- Time complexity is O(N).
- Space complexity is O(1).
