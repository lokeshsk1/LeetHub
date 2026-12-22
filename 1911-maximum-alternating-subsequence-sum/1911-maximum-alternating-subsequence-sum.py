class Solution:
    def maxAlternatingSum(self, nums: List[int]) -> int:

        n = len(nums)
        dp = [[0,0] for _ in range(n)]
        dp[0][0] = nums[0]
        
        # print(dp)

        for i in range(1, n):
            dp[i][0] = max(dp[i-1][0], dp[i-1][1] + nums[i], nums[i])
            dp[i][1] = max(dp[i-1][1], dp[i-1][0] - nums[i])
                
        # dp[i] = alt sum ending at i
        # dp[i][0] = sum ending at even index
        # dp[i][1] = sum ending at odd index

        # print(dp)

        return max(dp[-1])

