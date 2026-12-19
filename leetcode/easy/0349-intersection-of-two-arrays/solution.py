class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        nums1 = set(nums1)
        nums2 = set(nums2)
        # un = nums1.union(nums2)
        # inter = nums1.intersection(nums2) 
        # mx = un - inter
        # return list(mx)
        arr = []
        for i in nums1:
            if i in nums2:
                arr.append(i)
        return arr