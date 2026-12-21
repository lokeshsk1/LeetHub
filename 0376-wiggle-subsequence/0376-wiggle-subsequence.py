class Solution:
    def wiggleMaxLength(self, nums: list[int]) -> int:
    
        n = len(nums)

        if n == 1:
            return 1

        diff = [nums[i] - nums[i-1] for i in range(1, n)]

        print(diff)

        # if sum(diff) == 0:
        #     return 1

        dp = []
        for i in diff:
            if i==0:
                dp.append(0)
            else:
                dp.append(1)

        res = dp[0]

        for i in range(1, n-1):
            for j in range(i-1, -1, -1):
                if (diff[i] > 0 and diff[j] < 0 ) or (diff[i] < 0 and diff[j] > 0 ):
                    dp[i] = max(dp[i], dp[j] + 1)

            res = max(res, dp[i])
        
        print(dp)

        return res+1