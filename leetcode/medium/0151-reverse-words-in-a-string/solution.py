class Solution:
    def reverseWords(self, s: str) -> str:
        arr =[]
        s = s.strip().split()
        for i in s:
            arr.append(i)
        arr = arr[::-1]
        return " ".join(arr)