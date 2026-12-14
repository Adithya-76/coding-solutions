# Defanging an IP Address

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a valid (IPv4) IP `address`, return a defanged version of that IP address.

A  *defanged IP address*  replaces every period `"."` with `"[.]"`.

 

Original
Python3
 **Example 1:** 

```
Input: address = "1.1.1.1"
Output: "1[.]1[.]1[.]1"

```

 **Example 2:** 

```
Input: address = "255.100.50.0"
Output: "255[.]100[.]50[.]0"

```

 

 **Constraints:** 

- The given address is a valid IPv4 address.

## Solution

**Language:** Python  
**Runtime:** 46 ms (beats 57.08%)  
**Memory:** 19.2 MB (beats 12.59%)  
**Submitted:** 2026-12-14T15:40:33.303Z  

```py
class Solution:
    def defangIPaddr(self, address: str) -> str:
        address1 =  address.replace(".", "[.]")
        return address1
```

---

[View on LeetCode](https://leetcode.com/problems/defanging-an-ip-address/)