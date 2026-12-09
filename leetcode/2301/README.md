# 2301. Match Substring After Replacement

## Problem

- [2301. Match Substring After Replacement](https://leetcode.com/problems/match-substring-after-replacement)

## Solution

### 1. Simulation

```Python
class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        # {"a": set()}
        mappings_per_character = {}
        for old, new in mappings:
            if old not in mappings_per_character:
                mappings_per_character[old] = set()
            mappings_per_character[old].add(new)


        first_characters = [sub[0]]
        for replacement in list(mappings_per_character.get(sub[0], set())):
            first_characters.append(replacement)

        target = []
        n = len(sub)
        for first_character in first_characters:
            for idx, character in enumerate(s):
                if first_character == character and (idx + n - 1) < len(s):
                    target.append(s[idx:idx+n])

        for target_character in target:
            can_replaced = True
            idx = 0
            while idx < n:
                if (
                    target_character[idx] != sub[idx]
                    and target_character[idx] not in mappings_per_character.get(sub[idx], set())
                ):
                    can_replaced = False
                idx += 1

            if can_replaced:
                return True

        return False

```

- Time complexity is O(N^2).
- Space complexity is O(N).
