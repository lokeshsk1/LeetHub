class Solution:
    def largestDivisibleSubset(self, nums: list[int]) -> list[int]:
        
        nums.sort()
        n = len(nums)
        dp = [[num] for num in nums]

        for i in range(1, n):
            for j in range(i):
                if nums[i] % nums[j] == 0:
                    if len(dp[i]) < len(dp[j]) + 1:
                        dp[i] = dp[j] + [nums[i]]
            
        # print(dp)

        return max(dp, key=len)
                