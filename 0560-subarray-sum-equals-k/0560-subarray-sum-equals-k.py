class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        
        dt = defaultdict(int)
        dt[0] = 1

        pre_sum = 0
        res = 0

        for i in nums:

            pre_sum += i

            if pre_sum - k in dt:
                res += dt[pre_sum - k]

            dt[pre_sum] += 1
        
        return res
