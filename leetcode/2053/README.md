# 2053. Kth Distinct String in an Array

## Problem

- [2053. Kth Distinct String in an Array](https://leetcode.com/problems/kth-distinct-string-in-an-array)

## Solution

### 1. Using Hash Map

```Python
class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        visited = {}
        for string in arr:
            if string not in visited:
                visited[string] = False
            else:
                visited[string] = True

        count = 0
        for string in arr:
            if not visited[string]:
                count += 1
                if count == k:
                    return string

        return ""

```

- Time complexity is O(N).
- Space complexity is O(N).
