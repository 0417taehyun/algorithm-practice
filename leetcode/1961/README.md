# 1961. Check If String Is a Prefix of Array

## Problem

- [1961. Check If String Is a Prefix of Array](https://leetcode.com/problems/check-if-string-is-a-prefix-of-array)

## Solution

### 1. Using Three Pointers

```Python
class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        j = 0
        for word in words:
            i = 0
            while i < len(word) and j < len(s):
                if word[i] != s[j]:
                    return False
                i += 1
                j += 1

            if i != len(word):
                return False

            if j == len(s):
                break

        return j == len(s)

```

> N refers the combined words length, which means "".join(words)

- Time complexity is O(N).
- Space complexity is O(1).
