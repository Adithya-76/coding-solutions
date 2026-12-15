class Solution:
    def countOfElements(self, x, arr):
        # code here
        # for i in arr:
        #     if i < x:
        #         return arr.count(i)
        arr2 = []
        for i in arr:
            if i <= x:
                arr2.append(i)
        return len(arr2)
