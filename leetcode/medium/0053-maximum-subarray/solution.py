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