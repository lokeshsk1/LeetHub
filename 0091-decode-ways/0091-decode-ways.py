class Solution:
    def numDecodings(self, s: str) -> int:
        

        dp = [0] * (len(s)+1)
        dp[0] = 1

        for i in range(1, len(s)+1):

            if s[i-1] != '0':
                dp[i] += dp[i-1]
            if i > 1 and int(s[i-2] + s[i-1]) in range(10, 27):
                dp[i] += dp[i-2]
        
        print(dp)
        return dp[-1]