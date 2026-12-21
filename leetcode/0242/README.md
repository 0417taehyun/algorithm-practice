# 242. Valid Anagram

## Problem

- [242. Valid Anagram](https://leetcode.com/problems/valid-anagram)

## Solution

### 1. Usign Hash Map

```Python
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        counter = {}
        for character in s:
            counter[character] = counter.get(character, 0) + 1

        for character in t:
            if character not in counter:
                return False
            if counter[character] == 0:
                return False
            counter[character] -= 1

        for count in counter.values():
            if count > 0:
                return False

        return True

```

> There are only 26 lowercase English letters, so the space complexity is constant.

- Time complexity is O(N).
- Space complexity is O(1).
