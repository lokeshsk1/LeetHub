class Solution:
    def maxProductPath(self, grid: list[list[int]]) -> int:
        
        r = len(grid)
        c = len(grid[0])

        dp = [[[float('-inf'), float('inf')] for _ in range(c)] for _ in range(r)]

        for i in range(r):
            for j in range(c):

                curr = grid[i][j]

                if i==0 and j==0:
                    dp[i][j] = [grid[i][j], grid[i][j]]
                    continue
                if i == 0:
                    dp[i][j] = [curr*dp[i][j-1][0], curr*dp[i][j-1][0]]
                    continue
                if j == 0:
                    dp[i][j] = [curr*dp[i-1][j][0], curr*dp[i-1][j][0]]
                    continue

                top = dp[i-1][j]
                left = dp[i][j-1]

                dp[i][j] = [min(curr*top[0],curr*top[1], curr*left[0], curr*left[1]), max(curr*top[0],curr*top[1], curr*left[0], curr*left[1])]
        
        res = max(dp[-1][-1])

        return -1 if res<0 else res % (10**9 + 7)
