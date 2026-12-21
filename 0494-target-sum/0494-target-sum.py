class Solution:
    def findTargetSumWays(self, nums: list[int], target: int) -> int:

        # hmap = {}

        # def recurse(ind, tar):

        #     # print(ind, tar)

        #     if ind == len(nums):
        #         if tar == 0:
        #             return 1
        #         return 0

        #     if (ind, tar) in hmap:
        #         return hmap[(ind, tar)]

        #     pos = recurse(ind+1, tar - nums[ind])
        #     neg = recurse(ind+1, tar + nums[ind])

        #     hmap[(ind,tar)] = pos + neg
        #     return pos + neg


        # return recurse(0, target)


        tot = sum(nums)

        if abs(target) > tot or (tot+target) % 2 !=0:
            return 0

        sub_target = ((tot+target) // 2)

        dp = [0] * (sub_target + 1)
        dp[0] = 1

        for n in nums:
            for i in range(sub_target, n-1, -1):
                dp[i] += dp[i-n]
            
        # print(dp)
        
        return dp[-1]


