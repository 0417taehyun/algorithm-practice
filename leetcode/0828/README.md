# 828. Count Unique Characters of All Substrings of a Given String

## Problem

- [828. Count Unique Characters of All Substrings of a Given String](https://leetcode.com/problems/count-unique-characters-of-all-substrings-of-a-given-string)

## Solution

### 1. Contribution Method

```Python
class Solution:
    def uniqueLetterString(self, s: str) -> int:
        indexes = {}
        for idx, character in enumerate(s):
            if character not in indexes:
                indexes[character] = []
            indexes[character].append(idx)

        answer = 0

        # Each character can contribute to substrings if there are no same character
        # Therefore, think about the last_index and next_index of the character
        # substring = s[start:end] => s[last_index+1:next_index] => can contribute
        for positions in indexes.values():
            positions = [-1] + positions + [len(s)]
            for idx in range(1, len(positions)-1):
                # Substrings that ends with this position index
                end = positions[idx] - positions[idx-1]

                # Substrings that starts with this position index
                start = positions[idx+1] - positions[idx]

                answer += (end * start)

        return answer

```

- Time complexity is O(N).
- Space complexity is O(N).

### 2. Incremental Method

```Python
class Solution:
    def uniqueLetterString(self, s: str) -> int:
        first_last = {}
        second_last = {}

        answer = 0
        current_count = 0

        for idx, character in enumerate(s):
            prev = first_last.get(character, -1)
            prevprev = second_last.get(character, -1)

            # Gain unique = (idx - prev)
            # Loss unique = (prev - prevprev)
            # current_count = current_count + (gain - loss)
            gain = idx - prev
            loss = prev - prevprev
            current_count += (gain - loss)
            answer += current_count

            second_last[character] = prev
            first_last[character] = idx

        return answer

```

- Time complexity is O(N).
- Space complexity is O(N).
