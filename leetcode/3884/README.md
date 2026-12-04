# 3884. First Matching Character From Both Ends

## Problem

- [3884. First Matching Character From Both Ends](https://leetcode.com/problems/first-matching-character-from-both-ends)

## Solution

### 1. Two Pointers

```Python
class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        start, end = 0, len(s)-1
        while start <= end:
            if s[start] == s[end]:
                return start
            start += 1
            end -= 1

        return -1

```

- Time complexity is O(N).
- Space complexity is O(1).
