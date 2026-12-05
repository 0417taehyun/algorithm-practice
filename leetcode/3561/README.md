# 3561. Resulting String After Adjacent Removals

## Problem

- [3561. Resulting String After Adjacent Removals](https://leetcode.com/problems/resulting-string-after-adjacent-removals)

## Solution

### 1. Using Stack

```Python
class Solution:
    def resultingString(self, s: str) -> str:
        stack = [s[0]]
        for idx in range(1, len(s)):
            if stack and abs(ord(stack[-1])-ord(s[idx])) in (1, 25):
                stack.pop()
            else:
                stack.append(s[idx])

        return "".join(stack)

```

- Time complexity is O(N).
- Space complexity is O(N).
