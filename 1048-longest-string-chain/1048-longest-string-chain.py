class Solution:
    def longestStrChain(self, words: list[str]) -> int:
        

        words.sort(key = len)

        n = len(words)
        dp = [1] * n
        # dp[0] = 1

        for i in range(n):
            for j in range(i):
                if self.isPred(words[j], words[i]):
                    dp[i] = max(dp[i], dp[j]+1)
        
        # print(dp)
        return max(dp)



    def isPred(self, s1, s2):

        if len(s1)+1 != len(s2):
            return False
        
        for i in range(len(s2)):
            if s2[:i] + s2[i+1:] == s1:
                return True
        
        return False