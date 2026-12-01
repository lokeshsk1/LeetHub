class Solution:
    def longestPalindrome(self, s: str) -> str:
        
        if len(s) == 1:
            return s
            
        res = ''

        for i in range(len(s)-1):
            odd = self.eac(i,i,s)
            even = self.eac(i, i+1, s)
            res = max(res, odd, even, key = len)

            print(odd, even)
        
        return res
        

    def eac(self, i, j, s):

        while i>=0 and j<len(s) and s[i] == s[j]:
            i -= 1
            j += 1
        
        return s[i+1:j]
