# 2914. Minimum Number of Changes to Make Binary String Beautiful

## Problem

- [2914. Minimum Number of Changes to Make Binary String Beautiful](https://leetcode.com/problems/minimum-number-of-changes-to-make-binary-string-beautiful)

## Solution

### 1. Greedy

```Python
class Solution:
    def minChanges(self, s: str) -> int:
        answer = 0
        for idx in range(0, len(s), 2):
            if s[idx] != s[idx+1]:
                answer += 1
        return answer

```

- Time complexity is O(N).
- Space complexity is O(1).
