class Solution:
    def largestDivisibleSubset(self, nums: list[int]) -> list[int]:
        
        nums.sort()
        n = len(nums)
        dp = [[] for _ in range(n)]

        for i in range(n):
            dp[i] = [nums[i]]

        res = 1
        resl = dp[0]

        for i in range(1, n):
            for j in range(i):
                # print(nums[i], nums[j])
                if nums[i] % nums[j] == 0 or nums[j] % nums[i] == 0:
                    if len(dp[i]) < len(dp[j]) + 1:
                        dp[i] = dp[j][:]
                        dp[i].append(nums[i])
            
            res = max(res, len(dp[i]))
            if res == len(dp[i]):
                resl = dp[i]

        print(dp)

        return resl
                