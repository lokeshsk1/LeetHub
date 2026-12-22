class Solution:
    def minFallingPathSum(self, grid: list[list[int]]) -> int:
        
        r = len(grid); c = len(grid[0])

        # prevRow = grid[0][:]

        for i in range(1, r):
            for j in range(c):

                # currRow = grid[i][:]
                best = float('inf')

                for k in range(c):
                    if j == k:
                        continue
                    best = min(best, grid[i-1][k])

                grid[i][j] += best
                
                # prevRow = currRow[:]

        # print(grid)

        return min(grid[-1])
