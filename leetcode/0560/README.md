# 560. Subarray Sum Equals K

## Problem

- [560. Subarray Sum Equals K](https://leetcode.com/problems/subarray-sum-equals-k)

## Solution

### 1. Using Hash Map with Prefix Sum

```Python
class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        answer = 0
        prefix_sum = 0

        # {0: 1} means the current prefix sum meets the requirement
        counter = {0: 1}

        # prefix_sum[i:j] means prefix_sum[j] - prefix_sum[i]
        # So needs to find (prefix_sum[j] - prefix_sum[i] = k)
        # Consequently, count how many (prefix_sum[j] - k) exists using a hash map
        # `j` is a current index
        for num in nums:
            prefix_sum += num
            count = counter.get(prefix_sum-k, 0)
            answer += count
            counter[prefix_sum] = counter.get(prefix_sum, 0) + 1

        return answer

```

- Time complexity is O(N).
- Space complexity is O(N).
