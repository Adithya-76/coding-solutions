class Solution:
    def countOdds(self, low: int, high: int) -> int:
        # res = []
        # for i in range(low , high + 1):
        #     if i%2 != 0:
        #         res.append(i)
        # return len(res)
        return((high+1)//2 - low//2 )
