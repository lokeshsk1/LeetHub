class Solution:
    def uniquePathsWithObstacles(self, grid: list[list[int]]) -> int:
        
        r = len(grid)
        c = len(grid[0])

        dp = [[0]*c for _ in range(r)]


        for j in range(c):
            if grid[0][j] != 1:
                dp[0][j] = 1
            else:
                break
        
        for i in range(r):
            if grid[i][0] != 1:
                dp[i][0] = 1
            else:
                break
        
        for i in range(1, r):
            for j in range(1, c):
                if grid[i][j] == 1:
                    continue
                
                if grid[i-1][j] != 1:
                    dp[i][j] += dp[i-1][j]
                if grid[i][j-1] != 1:
                    dp[i][j] += dp[i][j-1]
        
        # print(dp)
        return dp[-1][-1]
