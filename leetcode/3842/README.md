# 3842. Toggle Light Bulbs

## Problem

- [3842. Toggle Light Bulbs](https://leetcode.com/problems/toggle-light-bulbs)

## Solution

### 1. Using Bucket Sort

```Python
class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        lights = [False] * 101
        for bulb in bulbs:
            lights[bulb] = not lights[bulb]

        return [bulb for bulb, light in enumerate(lights) if light]

```

- Time complexity is O(N).
- Space complexity is O(N).
