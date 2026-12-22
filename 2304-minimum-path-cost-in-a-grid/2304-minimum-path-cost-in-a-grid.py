class Solution:
    def minPathCost(self, grid: list[list[int]], moveCost: list[list[int]]) -> int:
        
        r = len(grid); c = len(grid[0])

        prevRow = grid[0]

        for i in range(1, r):
            currRow = grid[i][:]
            prevRow_first = prevRow[0]
            # print(prevRow)

            for j in range(c):
                grid[i][j] += grid[i-1][0] + moveCost[prevRow_first][j]

                for k in range(c):
                    prevRow_ele = prevRow[k]
                    prevRow_ele_cost = moveCost[prevRow_ele][j]

                    # print(currRow[j], prevRow_ele, prevRow_ele_cost)

                    grid[i][j] = min(grid[i][j], currRow[j] + grid[i-1][k] + prevRow_ele_cost)

            prevRow = currRow
        

        # print(grid)

        return min(grid[-1])

