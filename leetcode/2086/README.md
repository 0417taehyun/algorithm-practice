# 2086. Minimum Number of Food Buckets to Feed the Hamsters

## Problem

- [2086. Minimum Number of Food Buckets to Feed the Hamsters](https://leetcode.com/problems/minimum-number-of-food-buckets-to-feed-the-hamsters)

## Solution

### 1. Greedy

```Python
class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        answer = 0
        idx = 0
        while idx < len(hamsters):
            if hamsters[idx] == "H":
                # "_H._"
                if (
                    idx + 1 < len(hamsters)
                    and hamsters[idx+1] == "."
                ):
                    answer += 1
                    idx += 2
                # ".HH_"
                elif (
                    idx - 1 >= 0
                    and hamsters[idx-1] == "."
                ):
                    answer += 1
                # "HH_", "_HH", "_HHH_"
                else:
                    return -1
            idx += 1
        return answer

```

- Time complexity is O(N).
- Space complexity is O(1).
