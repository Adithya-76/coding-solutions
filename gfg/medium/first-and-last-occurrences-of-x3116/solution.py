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