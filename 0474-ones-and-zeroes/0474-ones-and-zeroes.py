class Solution:
    def findMaxForm(self, strs: list[str], m: int, n: int) -> int:
        
        dp = [[0] * (n+1) for i in range(m+1)]

        for s in strs:
            zeros = s.count('0')
            ones = s.count('1')

            # print(i, zeros, ones)

            if zeros > m and ones > n:
                continue

            for z in range(m, -1, -1):
                for o in range(n, -1, -1):

                    if z - zeros >= 0 and o - ones >= 0:

                        dp[z][o] = max(dp[z][o], dp[z-zeros][o-ones] + 1)

                    # print(dp)

        return dp[-1][-1]

