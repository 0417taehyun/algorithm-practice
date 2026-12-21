# 383. Ransom Note

## Problem

- [383. Ransom Note](https://leetcode.com/problems/ransom-note)

## Solution

### 1. Using Hash Map

```Python
class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        counter = {}
        for character in ransomNote:
            if character not in counter:
                counter[character] = 0
            counter[character] += 1

        for character in magazine:
            if character in counter and counter[character] > 0:
                counter[character] -= 1

        for count in counter.values():
            if count > 0:
                return False

        return True

```

> There are only 26 lowercase English letters, so the space complexity is constant.

- Time complexity is O(N).
- Space complexity is O(1).
