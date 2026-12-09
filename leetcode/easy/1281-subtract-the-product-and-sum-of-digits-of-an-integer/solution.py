class Solution:
    def subtractProductAndSum(self, n: int) -> int:
       li = []
       while n>0:
         r = n%10
         li.append(r)
         n//=10
       sum = 0
       mul = 1
       for i in li:
         sum +=i
         mul *= i
       return mul - sum