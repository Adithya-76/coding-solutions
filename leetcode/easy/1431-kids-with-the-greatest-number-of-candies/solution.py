class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        mx = max(candies)
        arr = []
        for  i in candies:
            if (i + extraCandies) >= mx:
                arr.append(True)
            else:
                arr.append(False)
        return arr
