# Reverse String

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Write a function that reverses a string. The input string is given as an array of characters `s`.

You must do this by modifying the input array in-place with `O(1)` extra memory.

 

Original
Python3
 **Example 1:** 

```
Input: s = ["h","e","l","l","o"]
Output: ["o","l","l","e","h"]

```

 **Example 2:** 

```
Input: s = ["H","a","n","n","a","h"]
Output: ["h","a","n","n","a","H"]

```

 

 **Constraints:** 

- 1 <= s.length <= 105
- s[i] is a printable ascii character.

## Solution

**Language:** Python  
**Runtime:** 4 ms (beats 17.68%)  
**Memory:** 23.6 MB (beats 19.83%)  
**Submitted:** 2026-12-14T16:04:28.765Z  

```py
class Solution:
    def reverseString(self, s: list[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        # """
        # s=s.reverse()
        i = 0
        j = len(s) - 1
        while i<j:
          s[i] , s[j] = s[j] ,s[i]
          i+=1
          j-=1  
        
```

---

[View on LeetCode](https://leetcode.com/problems/reverse-string/)