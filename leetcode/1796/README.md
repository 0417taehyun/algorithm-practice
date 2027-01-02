# 1796. Second Largest Digit in a String

## Problem

- [1796. Second Largest Digit in a String](https://leetcode.com/problems/second-largest-digit-in-a-string)

## Solution

### 1. Simulation

```Python
class Solution:
    def secondHighest(self, s: str) -> int:
        first, second = -1, -1
        for character in s:
            if character.isnumeric():
                num = int(character)
                if num > first:
                    first, second = num, first
                elif num > second and num < first:
                    second = num
        return second

```

- Time complexity is O(N).
- Space complexity is O(1).
