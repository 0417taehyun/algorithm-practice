# 3545. Minimum Deletions for At Most K Distinct Characters

## Problem

- [3545. Minimum Deletions for At Most K Distinct Characters](https://leetcode.com/problems/minimum-deletions-for-at-most-k-distinct-characters)

## Solution

### 1. Greedy with Sorting

```Python
class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        counter = {}
        for character in s:
            counter[character] = counter.get(character, 0) + 1

        return len(s) - sum(sorted(counter.values(), reverse=True)[:k])

```

> There are only 26 lowercase English letters, so the time complexity for sorting and space complexity is constant.

- Time complexity is O(N).
- Space complexity is O(1).
