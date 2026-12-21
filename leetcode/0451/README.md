# 451. Sort Characters By Frequency

## Problem

- [451. Sort Characters By Frequency](https://leetcode.com/problems/sort-characters-by-frequency)

## Solution

### 1. Using Hash Map and Bucket Sort

```Python
class Solution:
    def frequencySort(self, s: str) -> str:
        counter = {}
        max_count = 0
        for character in s:
            counter[character] = counter.get(character, 0) + 1
            max_count = max(max_count, counter[character])

        bucket = [[] for _ in range(max_count+1)]
        for character, count in counter.items():
            bucket[count].append(character)

        answer = []
        for count in range(len(bucket)-1, -1, -1):
            while bucket[count]:
                character = bucket[count].pop()
                answer.append(character*count)

        return "".join(answer)

```

- Time complexity is O(N).
- Space complexity is O(N).
