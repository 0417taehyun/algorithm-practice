# 459. Repeated Substring Pattern

## Problem

- [459. Repeated Substring Pattern](https://leetcode.com/problems/repeated-substring-pattern)

## Solution

### 1. Using Divisors

```Python
class Solution:
    def repeatedSubstringPattern(self, s: str) -> bool:
        n = len(s)
        for idx in range(1, n//2+1):
            if n % idx != 0:
                continue

            if s == s[:idx] * (n//idx):
                return True

        return False

```

- Time complexity is O(N\*sqrt(N)).
- Space complexity is O(1).
