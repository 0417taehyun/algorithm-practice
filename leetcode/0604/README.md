# 604. Design Compressed String Iterator

## Problem

- [604. Design Compressed String Iterator](https://leetcode.com/problems/design-compressed-string-iterator)

## Solution

### 1. Pre-computation using Queue

```Python
class StringIterator:

    def __init__(self, compressedString: str):
        self.queue = deque()

        idx = 0
        prev = ""
        count = []
        while idx < len(compressedString):
            if compressedString[idx].isalpha():
                if prev != "":
                    self.queue.append([prev, int("".join(count))])
                prev = compressedString[idx]
                count = []

            else:
                count.append(compressedString[idx])

            idx += 1

        self.queue.append([prev, int("".join(count))])

    def next(self) -> str:
        if not self.hasNext():
            return " "

        target = self.queue[0][0]
        self.queue[0][1] -= 1
        if self.queue[0][1] == 0:
            self.queue.popleft()
        return target

    def hasNext(self) -> bool:
        return len(self.queue) > 0


# Your StringIterator object will be instantiated and called as such:
# obj = StringIterator(compressedString)
# param_1 = obj.next()
# param_2 = obj.hasNext()
```

> Only initialization takes O(N) time complexity.

- Time complexity is O(N).
- Space complexity is O(N).

### 2. Demand-computation

```Python
class StringIterator:

    def __init__(self, compressedString: str):
        self.compressed_string = compressedString
        self.idx = 0
        self.current_character = ""
        self.current_count = 0

    def next(self) -> str:
        if not self.hasNext():
            return " "

        if self.current_count == 0:
            self.current_character = self.compressed_string[self.idx]
            self.idx += 1

            while (
                self.idx < len(self.compressed_string)
                and self.compressed_string[self.idx].isdigit()
            ):
                digit = self.compressed_string[self.idx]
                self.current_count = (self.current_count * 10) + int(digit)
                self.idx += 1

        self.current_count -= 1
        return self.current_character

    def hasNext(self) -> bool:
        return self.current_count > 0 or self.idx < len(self.compressed_string)


# Your StringIterator object will be instantiated and called as such:
# obj = StringIterator(compressedString)
# param_1 = obj.next()
# param_2 = obj.hasNext()

```

- Time complexity is O(N).
- Space complexity is O(N).
