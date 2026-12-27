# 3894. Traffic Signal Color

## Problem

- [3894. Traffic Signal Color](https://leetcode.com/problems/traffic-signal-color)

## Solution

### 1. Simulation

```Python
class Solution:
    def trafficSignal(self, timer: int) -> str:
        if timer == 0:
            return "Green"

        if timer == 30:
            return "Orange"

        if timer > 30 and timer <= 90:
            return "Red"

        return "Invalid"

```

- Time complexity is O(1).
- Space complexity is O(1).
