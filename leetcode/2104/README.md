# 2104. Sum of Subarray Ranges

## Problem

- [2104. Sum of Subarray Ranges](https://leetcode.com/problems/sum-of-subarray-ranges)

## Solution

### 1. Simulation

```Python
class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        answer = 0
        for i in range(len(nums)):
            max_num, min_num = nums[i], nums[i]
            for j in range(i, len(nums)):
                max_num = max(max_num, nums[j])
                min_num = min(min_num, nums[j])
                answer += (max_num - min_num)
        return answer

```

- Time complexity is O(N^2).
- Space complexity is O(1).

### 2.

```Python

```

- Time complexity is O().
- Space complexity is O().
