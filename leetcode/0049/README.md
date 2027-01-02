# 49. Group Anagrams

## Problem

- [49. Group Anagrams](https://leetcode.com/problems/group-anagrams)

## Solution

### 1. Using Hash Map

```Python
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # (ordered_word: [original_word])
        anagrams = {}
        for idx, word in enumerate(strs):
            ordered_word = "".join(sorted(word))
            if ordered_word in anagrams:
                anagrams[ordered_word].append(word)
            else:
                anagrams[ordered_word] = [word]

        answer = []
        for words in anagrams.values():
            answer.append(words)

        return answer


```

> K refers the length of word

- Time complexity is O(N\*KlogK).
- Space complexity is O(N+K).

### 2. Using Couting Sort

```Python
class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        size = ord("z")-ord("a")+1
        anagrams = {}
        for word in strs:
            counter = [0] * size
            for character in word:
                counter[ord(character)-ord("a")] += 1

            key = tuple(counter)
            if key not in anagrams:
                anagrams[key] = []
            anagrams[key].append(word)

        return [group for group in anagrams.values()]

```

> K refers the length of word

- Time complexity is O(N\*K).
- Space complexity is O(N+K).
