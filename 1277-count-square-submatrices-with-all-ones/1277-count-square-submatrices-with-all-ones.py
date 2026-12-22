class Solution:
    def countSquares(self, grid: list[list[int]]) -> int:

        r = len(grid); c = len(grid[0])
        res = 0
        
        for i in range(r):
            for j in range(c):

                if i==0 or j==0:
                    res += grid[i][j]
                    continue

                tar = grid[i][j]
                if tar and grid[i-1][j] >= tar and grid[i-1][j-1] >= tar and grid[i][j-1] >= tar:
                    grid[i][j] = min(grid[i-1][j-1], grid[i-1][j], grid[i][j-1]) + 1

                res += grid[i][j]
        
        print(grid)

        return res