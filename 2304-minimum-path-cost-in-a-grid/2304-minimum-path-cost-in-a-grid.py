class Solution:
    def minPathCost(self, grid: list[list[int]], moveCost: list[list[int]]) -> int:
        
        r = len(grid); c = len(grid[0])

        prevRow = grid[0][:]

        for i in range(1, r):
            currRow = grid[i][:]
            # print(prevRow)

            for j in range(c):
                best = float('inf')

                for k in range(c):
                    prevRow_ele = prevRow[k]
                    prevRow_ele_cost = moveCost[prevRow_ele][j]

                    # print(currRow[j], prevRow_ele, prevRow_ele_cost)

                    best = min(best, grid[i-1][k] + prevRow_ele_cost)
                
                grid[i][j] += best

            prevRow = currRow[:]
        

        # print(grid)

        return min(grid[-1])

