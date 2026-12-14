# Valid Palindrome

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

A phrase is a  **palindrome**  if, after converting all uppercase letters into lowercase letters and removing all non-alphanumeric characters, it reads the same forward and backward. Alphanumeric characters include letters and numbers.

Given a string `s`, return `true` *if it is a  **palindrome**, or* `false` *otherwise*.

 

Original
Python3
 **Example 1:** 

```
Input: s = "A man, a plan, a canal: Panama"
Output: true
Explanation: "amanaplanacanalpanama" is a palindrome.

```

 **Example 2:** 

```
Input: s = "race a car"
Output: false
Explanation: "raceacar" is not a palindrome.

```

 **Example 3:** 

```
Input: s = " "
Output: true
Explanation: s is an empty string "" after removing non-alphanumeric characters.
Since an empty string reads the same forward and backward, it is a palindrome.

```

 

 **Constraints:** 

- 1 <= s.length <= 2 * 105
- s consists only of printable ASCII characters.

## Solution

**Language:** Python  
**Runtime:** 8 ms (beats 67.90%)  
**Memory:** 20.8 MB (beats 20.03%)  
**Submitted:** 2026-12-14T15:52:34.962Z  

```py
class Solution:
    def isPalindrome(self, s: str) -> bool:
        alph = "abcdefghijklmnopqrstuvwxyz0123456789"
        s = s.lower()
        ans= []

        for i in s:
            if i in alph:
                ans += i
        # if len(s) == 1:
        #     return False
        # if len(s) == 0:
        #     return True
        if ans == ans[::-1]:
            return True
        else:
            return False

```

---

[View on LeetCode](https://leetcode.com/problems/valid-palindrome/)