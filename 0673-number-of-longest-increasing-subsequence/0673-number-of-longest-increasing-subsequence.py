class Solution:
    def findNumberOfLIS(self, nums: list[int]) -> int:
        
        n = len(nums)
        dp = [1]*n
        count = [1]*n

        res = 1

        for i in range(1, n):
            for j in range(i-1, -1, -1):
                if nums[j] < nums[i]:
                    
                    if dp[i] < dp[j]+1:
                        dp[i] = dp[j]+1
                        count[i] = count[j]
                    elif dp[i] == dp[j]+1:
                        count[i] += count[j]

            res = max(res, dp[i])

        # print(dp, count)

        rest = 0
        for i in range(len(dp)):
            if dp[i] == res:
                rest += count[i]

        return rest