class Solution:
    def lengthOfLIS(self, nums: list[int]) -> int:
        
        n = len(nums)
        dp = [1]*n

        res = 1

        for i in range(1, n):
            for j in range(i-1, -1, -1):
                if nums[j] < nums[i]:
                    dp[i] = max(dp[i], dp[j] + 1)

            res = max(res, dp[i])

        # print(dp)
        
        return res