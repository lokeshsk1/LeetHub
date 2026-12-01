class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        
        zero_end = 0
        one_end = 0
        two_start = len(nums)-1

        while one_end <= two_start:

            if nums[one_end] == 0:
                nums[zero_end], nums[one_end] = nums[one_end], nums[zero_end]
                zero_end += 1
                one_end += 1
            elif nums[one_end] == 2:
                nums[two_start], nums[one_end] = nums[one_end], nums[two_start]
                two_start -= 1
            else:
                one_end += 1
        
        return nums
