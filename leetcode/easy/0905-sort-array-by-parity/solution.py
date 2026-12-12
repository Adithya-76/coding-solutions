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
