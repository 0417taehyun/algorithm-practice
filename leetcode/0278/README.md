# 278. First Bad Version

## Problem

- [278. First Bad Version](https://leetcode.com/problems/first-bad-version)

## Solution

### 1. Using Binary Search

```Python
# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        start, end = 1, n
        while start < end:
            mid = (start + end) // 2
            if isBadVersion(version=mid):
                end = mid
            else:
                start = mid + 1

        return end

```

- Time complexity is O(logN).
- Space complexity is O(1).
