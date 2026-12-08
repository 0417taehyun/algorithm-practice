# 2256. Minimum Average Difference

## Problem

- [2256. Minimum Average Difference](https://leetcode.com/problems/minimum-average-difference)

## Solution

### 1. Using Prefix and Suffix

```Python
class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        prefix, suffix = [], [0]

        prev = 0
        for idx, num in enumerate(nums, start=1):
            prefix.append((prev+num)//idx)
            prev += num

        prev = 0
        for idx in range(len(nums)-1, 0, -1):
            curr = nums[idx]
            base = len(nums)-idx
            suffix.append((prev+curr)//base)
            prev += curr

        suffix.reverse()

        answer, min_diff = 10**5+1, 10**5+1
        for idx, (curr, left) in enumerate(zip(prefix, suffix)):
            curr_diff = abs(curr-left)
            if curr_diff < min_diff:
                answer = idx
                min_diff = curr_diff

        return answer

```

- Time complexity is O(N).
- Space complexity is O(N).
