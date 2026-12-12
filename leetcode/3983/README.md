# 3983. Subsequence After One Replacement

## Problem

- [3983. Subsequence After One Replacement](https://leetcode.com/problems/subsequence-after-one-replacement)

## Solution

### 1. Dynamic Programming

```Python
class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n = len(s)
        dp0 = 0 # Maximum matched length without replacement
        dp1 = 0 # Maximum matched length with replacement

        for character in t:
            if dp1 < n and s[dp1] == character:
                dp1 += 1

            if dp0 < n:
                # Compare with using replacement this step
                dp1 = max(dp1, dp0+1)
                if s[dp0] == character:
                    dp0 += 1

            if dp1 == n:
                return True

        return dp0 == n or dp1 == n

```

- Time complexity is O(N).
- Space complexity is O(1).
