# First and Last in Sorted

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given a sorted array  **arr[]**  with possibly some duplicates, find the first and last occurrences of an element  **x**  in the given array.
 **Note:**  If the number  **x**  is not found in the array then return both the indices as -1.

 **Examples:** 

```
Input: arr[] = [1, 3, 5, 5, 5, 5, 67, 123, 125], x = 5
Output: [2, 5]
Explanation: First occurrence of 5 is at index 2 and last occurrence of 5 is at index 5

```

```
Input: arr[] = [1, 3, 5, 5, 5, 5, 7, 123, 125], x = 7
Output: [6, 6]
Explanation: First and last occurrence of 7 is at index 6

```

```
Input: arr[] = [1, 2, 3], x = 4
Output: [-1, -1]
Explanation: No occurrence of 4 in the array, so, output is [-1, -1]
```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-15T08:20:37.373Z  

```py
class Solution:
    def find(self, arr, x):
        # code here
        # if arr.count()
        if x not in arr:
            return -1 , -1
        first = arr.index(x) 
        # for i in range(len(arr)-1 , -1 , -1):
        #     if arr[i] == x:
        #         second =  arr.index(i)
        #         break
        arr2 = arr[::-1]
        second = arr2.index(x)
        second = len(arr)-1 -second
        return first , second


        # arr2 = arr[::-1]
        # for i in arr2:
        #     sec = arr2.index(x)
        # return first , sec
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/first-and-last-occurrences-of-x3116/1)