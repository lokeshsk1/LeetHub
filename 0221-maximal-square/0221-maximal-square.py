class Solution:
    def maximalSquare(self, matrix: list[list[str]]) -> int:
        
        r = len(matrix)
        c = len(matrix[0])
        res = 0

        for i in range(r):
            for j in range(c):

                matrix[i][j] = int(matrix[i][j])

                if i == 0 or j == 0:
                    res = max(res, matrix[i][j] ** 2)
                    continue

                if matrix[i][j]:
                    matrix[i][j] = min(matrix[i-1][j-1], matrix[i][j-1], matrix[i-1][j]) + 1
                
                res = max(res, matrix[i][j] ** 2)
        
        print(matrix)
        return res