class Solution:
    def findTargetSumWays(self, nums: list[int], target: int) -> int:

        hmap = {}

        def recurse(ind, tar):

            # print(ind, tar)

            if ind == len(nums):
                if tar == 0:
                    return 1
                return 0

            if (ind, tar) in hmap:
                return hmap[(ind, tar)]

            pos = recurse(ind+1, tar - nums[ind])
            neg = recurse(ind+1, tar + nums[ind])

            hmap[(ind,tar)] = pos + neg
            return pos + neg


        return recurse(0, target)