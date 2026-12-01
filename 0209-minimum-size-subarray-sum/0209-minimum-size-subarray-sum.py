class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        

        l = 0
        r = 0

        curr_sum = 0
        res = len(nums)+1

        while r < len(nums):

            curr_sum += nums[r]

            while curr_sum >= target:
                res = min(res, r-l+1)
                curr_sum -= nums[l]
                l += 1
            
            r += 1

        
        return 0 if res == len(nums)+1 else res