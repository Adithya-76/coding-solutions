class Solution:
    def maxSubarraySum(self, arr):
        # Code here
        cur = 0
        maxi = arr[0]
        for i in range(len(arr)):
            cur += arr[i]
            if cur >= maxi:
                maxi = cur
            if cur < 0:
                cur = 0
        return maxi