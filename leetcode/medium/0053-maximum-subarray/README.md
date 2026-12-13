# Maximum Subarray

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given an integer array `nums`, find the subarray with the largest sum, and return  *its sum*.

 

Original
Python3
 **Example 1:** 

```
Input: nums = [-2,1,-3,4,-1,2,1,-5,4]
Output: 6
Explanation: The subarray [4,-1,2,1] has the largest sum 6.

```

 **Example 2:** 

```
Input: nums = [1]
Output: 1
Explanation: The subarray [1] has the largest sum 1.

```

 **Example 3:** 

```
Input: nums = [5,4,-1,7,8]
Output: 23
Explanation: The subarray [5,4,-1,7,8] has the largest sum 23.

```

 

 **Constraints:** 

- 1 <= nums.length <= 105
- -104 <= nums[i] <= 104

 

 **Follow up:**  If you have figured out the `O(n)` solution, try coding another solution using the  **divide and conquer**  approach, which is more subtle.

## Solution

**Language:** Python  
**Runtime:** 26 ms (beats 90.17%)  
**Memory:** 31.1 MB (beats 92.66%)  
**Submitted:** 2026-12-13T12:41:31.609Z  

```py
class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        cur = 0
        max = nums[0]
        n = len(nums)
        for i in range(n):
            cur += nums[i]
            if cur > max:
                max = cur
            if cur < 0:
                cur = 0
        return max
```

---

[View on LeetCode](https://leetcode.com/problems/maximum-subarray/)