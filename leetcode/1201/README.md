# 1201. Ugly Number III

## Problem

- [1201. Ugly Number III](https://leetcode.com/problems/ugly-number-iii)

## Solution

### 1. Binary Search

```Python
class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        ablcm = math.lcm(a, b)
        bclcm = math.lcm(b, c)
        calcm = math.lcm(c, a)
        abclcm = math.lcm(a, b, c)


        def count_ugly_numbers(number: int) -> int:
            return (
                number // a
                + number // b
                + number // c
                - number // ablcm
                - number // bclcm
                - number // calcm
                + number // abclcm
            )


        start, end = 1, 2*10**9
        while start < end:
            mid = (start + end) // 2
            if count_ugly_numbers(number=mid) >= n:
                end = mid
            else:
                start = mid + 1
        return start

```

- Time complexity is O(logN).
- Space complexity is O(1).
