# 3738. Longest Non-Decreasing Subarray After Replacing at Most One Element

## Problem

- [3738. Longest Non-Decreasing Subarray After Replacing at Most One Element](https://leetcode.com/problems/longest-non-decreasing-subarray-after-replacing-at-most-one-element)

## Solution

### 1. Using Prefix and Suffix

```Python
class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)

        # Maximum length of non-decreasing subarray ending with index i
        prefix = [1] * n
        for idx in range(1, n):
            if nums[idx-1] <= nums[idx]:
                prefix[idx] = prefix[idx-1] + 1

        # Maximum length of non-decreasing subarray starting with index i
        suffix = [1] * n
        for idx in range(n-2, -1, -1):
            if nums[idx] <= nums[idx+1]:
                suffix[idx] = suffix[idx+1] + 1

        answer = max(prefix)
        for idx in range(n):
            left = 0
            if idx > 0:
                left = prefix[idx-1]

            right = 0
            if idx < n-1:
                right = suffix[idx+1]

            # Can connect left side and right side by replacing current num
            if idx > 0 and idx < n-1 and nums[idx-1] <= nums[idx+1]:
                answer = max(answer, left+right+1)

            # Can only extend from left or right by replacing current num
            else:
                answer = max(answer, left+1, right+1)

        return answer

```

- Time complexity is O(N).
- Space complexity is O(N).

### 2. Space Optimization

```Python
class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        answer = 1
        prev = 0
        left = 0

        while left < len(nums):
            right = left
            while (right + 1) < len(nums) and nums[right] <= nums[right+1]:
                right += 1

            curr = right - left + 1
            answer = max(answer, min(len(nums), curr+1))

            if (
                left > 0
                and (
                    prev == 1                       # Replace nums[left-1]
                    or curr == 1                    # Replace nums[left]
                    or nums[left-2] <= nums[left]   # Replace nums[left-1] (Guarantee that left >= 2 due to prev != 1)
                    or nums[left-1] <= nums[left+1] # Replace nums[left]   (Guarantee that left+1 < len(nums) due to cur != 1)
                )
            ):
                answer = max(answer, prev+curr)

            prev = curr
            left = right + 1

        return answer

```

- Time complexity is O(N).
- Space complexity is O(1).
