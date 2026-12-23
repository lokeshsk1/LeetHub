class Solution:
    def lastStoneWeightII(self, stones: list[int]) -> int:
        
        n = len(stones)

        # posSum - negSum = target
        # posSUm + negSum = total
        ## 2*posSum = target + total => posSum = target + total // 2

        tot = sum(stones)
        targetSum = tot // 2
        
        dp = [False]*(targetSum+1)
        dp[0] = True

        for s in stones:
            for i in range(targetSum, s-1, -1):
                if dp[i-s]:
                    dp[i] = True 
                
        # print(dp)
        
        for i in range(targetSum, -1, -1):
            if dp[i]:
                return tot - 2*i

        return 0