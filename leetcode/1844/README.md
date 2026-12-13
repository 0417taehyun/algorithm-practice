# 1844. Replace All Digits with Characters

## Problem

- [1844. Replace All Digits with Characters](https://leetcode.com/problems/replace-all-digits-with-characters)

## Solution

### 1. Simulation

```Python
class Solution:
    def replaceDigits(self, s: str) -> str:
        answer = []
        for idx in range(0, len(s), 2):
            answer.append(s[idx])
            if (idx + 1) < len(s):
                answer.append(chr(ord(s[idx]) + int(s[idx+1])))

        return "".join(answer)

```

- Time complexity is O(N).
- Space complexity is O(N).
