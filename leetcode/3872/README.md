# 3872. Longest Arithmetic Sequence After Changing At Most One Element

## Problem

- [3872. Longest Arithmetic Sequence After Changing At Most One Element](https://leetcode.com/problems/longest-arithmetic-sequence-after-changing-at-most-one-element)

## Solution

### 1. Using Prefix and Suffix

```Python
class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)

        prefix = [[1, 0]] * n
        for idx in range(1, n):
            difference = nums[idx] - nums[idx-1]
            if difference == prefix[idx-1][1]:
                prefix[idx] = [prefix[idx-1][0]+1, difference]
            else:
                prefix[idx] = [2, difference]

        suffix = [[1, 0]] * n
        for idx in range(n-2, -1, -1):
            difference = nums[idx+1] - nums[idx]
            if difference == suffix[idx+1][1]:
                suffix[idx] = [suffix[idx+1][0]+1, difference]
            else:
                suffix[idx] = [2, difference]

        answer = min(n, max([count for count, difference in prefix])+1)

        for idx in range(1, n-1):
            difference = nums[idx+1] - nums[idx-1]
            if difference % 2 != 0:
                continue
            difference //= 2

            if difference == prefix[idx-1][1]:
                answer = max(answer, prefix[idx-1][0]+2) # Extend nums[idx] and nums[idx+1]

            if difference == suffix[idx+1][1]:
                answer = max(answer, suffix[idx+1][0]+2) # Extend nums[idx-1] and nums[idx]

            if difference == prefix[idx-1][1] and difference == suffix[idx+1][1]:
                answer = max(answer, prefix[idx-1][0]+suffix[idx+1][0]+1) # Extend from left, nums[idx], and right

        return answer

```

- Time complexity is O(N).
- Space complexity is O(N).
