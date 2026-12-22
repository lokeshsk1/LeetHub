class Solution:
    def maxProductPath(self, grid: list[list[int]]) -> int:
        
        r = len(grid)
        c = len(grid[0])

        dp = [[None] * c for _ in range(r)]

        for i in range(r):
            for j in range(c):

                curr = grid[i][j]
                prev = []

                if i != 0:
                    prev += dp[i-1][j]
                if j != 0:
                    prev += dp[i][j-1]

                vals = [curr * i for i in prev] or [curr]

                dp[i][j] = [min(vals), max(vals)]
        
        res = dp[-1][-1][1]

        return -1 if res<0 else res % (10**9 + 7)
