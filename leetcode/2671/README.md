# 2671. Frequency Tracker

## Problem

- [2671. Frequency Tracker](https://leetcode.com/problems/frequency-tracker)

## Solution

### 1. Using two Hash Maps

```Python
class FrequencyTracker:

    def __init__(self):
        # {number: count}
        self.counter = {}

        # {counter: numbers}
        self.frequencies = {}

    def add(self, number: int) -> None:
        prev = self.counter.get(number, 0)
        self.counter[number] = prev + 1
        self.updateFrequencies(prev=prev, curr=prev+1)

    def deleteOne(self, number: int) -> None:
        prev = self.counter.get(number, 0)
        if prev == 0:
            return

        self.counter[number] = prev - 1
        self.updateFrequencies(prev=prev, curr=prev-1)

    def hasFrequency(self, frequency: int) -> bool:
        return self.frequencies.get(frequency, 0) > 0

    def updateFrequencies(self, prev: int, curr: int) -> None:
        if prev != 0 and prev in self.frequencies and self.frequencies[prev] > 0:
            self.frequencies[prev] -= 1
        if curr != 0:
            self.frequencies[curr] = self.frequencies.get(curr, 0) + 1



# Your FrequencyTracker object will be instantiated and called as such:
# obj = FrequencyTracker()
# obj.add(number)
# obj.deleteOne(number)
# param_3 = obj.hasFrequency(frequency)
```

> Each operation takes O(1) time complexity

- Time complexity is O(N).
- Space complexity is O(N).
