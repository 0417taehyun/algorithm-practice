# 1218. Longest Arithmetic Subsequence of Given Difference

## Problem

- [1218. Longest Arithmetic Subsequence of Given Difference](https://leetcode.com/problems/longest-arithmetic-subsequence-of-given-difference)

## Solution

### 1. Using Hash Map with Case Analysis

```Python
class Solution:
    def longestSubsequence(self, arr: list[int], difference: int) -> int:
        answer = 1
        counter = {}
        for num in arr:
            if num in counter:
                if (num - difference) in counter:
                    counter[num] = counter[num-difference] + 1

            else:
                if (num - difference) in counter:
                    counter[num] = counter[num-difference] + 1
                else:
                    counter[num] = 1

            answer = max(answer, counter[num])

        return answer

```

- Time complexity is O(N).
- Space complexity is O(N).

### 2. Dynamic Programming

```Python
class Solution:
    def longestSubsequence(self, arr: list[int], difference: int) -> int:
        answer = 1
        counter = {}
        for num in arr:
            counter[num] = counter.get(num-difference, 0) + 1
            answer = max(answer, counter[num])
        return answer

```

- Time complexity is O(N).
- Space complexity is O(N).
