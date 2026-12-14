class Solution:
    def isPalindrome(self, s: str) -> bool:
        alph = "abcdefghijklmnopqrstuvwxyz0123456789"
        s = s.lower()
        ans= []

        for i in s:
            if i in alph:
                ans += i
        # if len(s) == 1:
        #     return False
        # if len(s) == 0:
        #     return True
        if ans == ans[::-1]:
            return True
        else:
            return False
