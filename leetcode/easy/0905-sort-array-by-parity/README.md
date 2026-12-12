# Sort Array By Parity

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given an integer array `nums`, move all the even integers at the beginning of the array followed by all the odd integers.

Return  ***any array**  that satisfies this condition*.

 

Original
Python3
 **Example 1:** 

```
Input: nums = [3,1,2,4]
Output: [2,4,3,1]
Explanation: The outputs [4,2,3,1], [2,4,1,3], and [4,2,1,3] would also be accepted.

```

 **Example 2:** 

```
Input: nums = [0]
Output: [0]

```

 

 **Constraints:** 

- 1 <= nums.length <= 5000
- 0 <= nums[i] <= 5000

## Solution

**Language:** Python  
**Runtime:** 0 ms (beats 100.00%)  
**Memory:** 19.8 MB (beats 17.48%)  
**Submitted:** 2026-12-12T14:14:01.675Z  

```py
class Solution:
    def sortArrayByParity(self, nums: list[int]) -> list[int]:
        ans = []
        ans2 = []
        if nums == 0:
            return 0
        for i in nums:
            if i%2 == 0:
                ans.append(i)
            else: 
                ans2.append(i)
        ans.extend(ans2)
        return ans

```

---

[View on LeetCode](https://leetcode.com/problems/sort-array-by-parity/)