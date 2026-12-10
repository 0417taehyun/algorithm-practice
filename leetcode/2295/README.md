# 2295. Replace Elements in an Array

## Problem

- [2295. Replace Elements in an Array](https://leetcode.com/problems/replace-elements-in-an-array)

## Solution

### 1. Two Hash Maps

```Python
class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        by_old = {}  # {old: last_new}
        by_new = {}  # {last_new: origin}

        for old, new in operations:
            if old not in by_new:
                by_old[old] = new
                by_new[new] = old
            else:
                origin = by_new.pop(old)
                by_new[new] = origin
                by_old[origin] = new

        for idx, num in enumerate(nums):
            if num in by_old:
                nums[idx] = by_old[num]

        return nums

```

- Time complexity is O(N).
- Space complexity is O(N).

### 2. Single Hash Map to Keep Index

```Python
class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        indexes = {num: idx for idx, num in enumerate(nums)}
        for old, new in operations:
            idx = indexes[old]
            nums[idx] = new
            indexes.pop(old)
            indexes[new] = idx
        return nums

```

- Time complexity is O(N).
- Space complexity is O(N).
