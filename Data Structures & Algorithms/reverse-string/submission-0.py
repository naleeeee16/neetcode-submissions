class Solution:
    def reverseString(self, s: List[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """
        i = 0
        j = len(s)-1
        print(i,j)
        k = 0
        print(len(s)//2 + len(s)%2)
        for k in range(len(s)//2 + len(s)%2):
            t = s[i+k]
            s[i+k] = s[j-k]
            s[j-k] = t



        