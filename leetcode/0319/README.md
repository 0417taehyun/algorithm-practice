# 319. Bulb Switcher

## Problem

- [319. Bulb Switcher](https://leetcode.com/problems/bulb-switcher)

## Solution

### 1. Math

```Python
class Solution:
    def bulbSwitch(self, n: int) -> int:
        answer = 0
        number = 1
        while number*number <= n:
            answer += 1
            number += 1

        return answer

```

- Time complexity is O(sqrt(N)).
- Space complexity is O(1).

### 2. Math with Time Optmization

```Python
class Solution:
    def bulbSwitch(self, n: int) -> int:
        return int(n**0.5)

```

- Time complexity is O(1).
- Space complexity is O(1).
