class Solution:
    def minFallingPathSum(self, grid: list[list[int]]) -> int:
        
        r = len(grid); c = len(grid[0])

        for i in range(1, r):

            min1, min2 = heapq.nsmallest(2, grid[i-1])

            for j in range(c):

                grid[i][j] += min1 if grid[i-1][j]!=min1 else min2
                
        # print(grid)

        return min(grid[-1])
