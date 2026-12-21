class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        

        # dp[i] = ways to make amount i

        # dp[0] = 1
        # dp[1] = dp[0] + coin1 = 1way
        # 1

        # dp[2] = dp[1] + coin1 & dp[0] + coin2 = 1way + 1way = 2way
        # 1+1, 2

        # dp[3] = dp[2] + coin1 & dp[1] + coin2 = 2way + 1way = 3way
        # 1+1+1, 2+1, 1+2

        # dp[4] = dp[3] + coin1 & dp[2] + coin2 = 3way + 2way = 5way
        # dp[5] = dp[3] + coin2 & dp[4] + coin1 + dp[0] + coin5 = 3way + 


        dp = [0] * (amount+1)
        dp[0] = 1

        for c in coins:

            for i in range(1, amount+1):

                if i >= c:
                    dp[i] += dp[i - c]
        
        print(dp)
        
        return dp[-1]


        # 1
        # 2, 1+1
        # 2+1, 1+2