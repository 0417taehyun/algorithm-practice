# 2063. Vowels of All Substrings

## Problem

- [2063. Vowels of All Substrings](https://leetcode.com/problems/vowels-of-all-substrings)

## Solution

### 1. Incremental Method

```Python
class Solution:
    def countVowels(self, word: str) -> int:
        answer = 0
        prev_vowels = 0
        vowels = {"a", "e", "i", "o", "u"}

        for idx, character in enumerate(word, start=1):
            if character in vowels:
                prev_vowels += idx

            answer += prev_vowels

        return answer

```

- Time complexity is O(N).
- Space complexity is O(1).
