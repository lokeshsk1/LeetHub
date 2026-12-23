class Solution:
    def findLongestChain(self, pairs: list[list[int]]) -> int:
        
        pairs.sort(key = lambda x : x[0])

        n = len(pairs)
        dp = [[1,pairs[i][1]] for i in range(n)]

        # print(dp)

        for i in range(1, n):
            for j in range(i):
                if dp[i][0] < (dp[j][0] + 1) and pairs[j][1] < pairs[i][0]:
                    dp[i][0] = max(dp[i][0], dp[j][0]+1)
                    dp[i][1] = pairs[j][1]
        

        # print(dp)

        return dp[-1][0]