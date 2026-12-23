# 2262. Total Appeal of A String

## Problem

- [2262. Total Appeal of A String](https://leetcode.com/problems/total-appeal-of-a-string)

## Solution

### 1. Contribution Method

```Python
class Solution:
    def appealSum(self, s: str) -> int:
        answer = 0
        last_indexes = {}
        for idx, character in enumerate(s):
            last_index = last_indexes.get(character, -1)

            possible_start_count = idx - last_index
            possible_end_count = len(s) - idx
            combination_count = possible_start_count * possible_end_count

            answer += combination_count

            last_indexes[character] = idx

        return answer

```

> The space complexity is constant because there are only 26 characters of lowercase English letters.

- Time complexity is O(N).
- Space complexity is O(1).

### 2. Incremental Method

```Python
class Solution:
    def appealSum(self, s: str) -> int:
        answer = 0
        prev_substrings = 0
        last_indexes = {}
        for idx, character in enumerate(s):
            last_index = last_indexes.get(character, -1)
            prev_substrings += (idx - last_index)
            answer += prev_substrings
            last_indexes[character] = idx

        return answer

```

> The space complexity is constant because there are only 26 characters of lowercase English letters.

- Time complexity is O(N).
- Space complexity is O(1).
