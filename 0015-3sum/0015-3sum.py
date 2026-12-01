class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        
        nums.sort()
        res = []

        for i in range(len(nums)-2):

            if nums[i] > 0:
                break

            if i == 0 or nums[i] != nums[i-1]:

                j = i + 1
                k = len(nums)-1

                print(i, nums[i], j, nums[j], k, nums[k])

                while j < k:
                    tot = nums[i] + nums[j] + nums[k]
                    if tot == 0:
                        res.append([nums[i], nums[j], nums[k]])

                        while j < k and nums[j] == nums[j+1]:
                            j += 1

                        j += 1
                        k -= 1
                    elif tot < 0:
                        j += 1
                    else:
                        k -= 1
        return res

        # [0,0,0,0,0,1,1,2]