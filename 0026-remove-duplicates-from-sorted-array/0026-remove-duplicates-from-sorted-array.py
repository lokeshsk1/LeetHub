class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        
        p = 0
        i = 1

        while i < len(nums):

            if nums[i] != nums[p]:
                p += 1
                nums[p] = nums[i]
                i += 1
            else:
                i += 1
        
        return p+1


