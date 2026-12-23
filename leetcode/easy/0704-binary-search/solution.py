class Solution(object):
    def search(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: int
        """
        n = len(nums)
        low = 0
        high = n-1
       
        
        if target not in nums:
            return -1
        while low <= high:
            mid = (low + high)//2
            if nums[mid] == target:
               return mid
           
            if nums[mid] > target:
                high = mid-1
            if nums[mid] < target:
                low = mid+1
        return mid

        