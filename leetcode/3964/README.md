# 3964. Minimum Lights to Illuminate a Road

## Problem

- [3964. Minimum Lights to Illuminate a Road](https://leetcode.com/problems/minimum-lights-to-illuminate-a-road)

## Solution

### 1. Greedy

```Python
class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        roads = [0] * (n + 1)

        for idx, light in enumerate(lights):
            if light > 0:
                # Mark only start and end
                roads[max(0, idx-light)] += 1
                roads[min(n, idx+light+1)] -= 1

        # If all positiions are dark, we need to handle them by using this fake last value.
        roads[n] += 1

        answer = 0
        dark_area = 0
        light_count = 0
        for light in roads:
            light_count += light
            if light_count > 0:
                # We can only and a single bulb for each position.
                # Therefore, each bulb can cover from idx-1 to idx+1, which means three areas.
                # We need to round up the count of bulbs after dividing by three.
                answer += ((dark_area + 2) // 3)
                dark_area = 0
            else:
                dark_area += 1

        return answer

```

- Time complexity is O(N).
- Space complexity is O(N).
