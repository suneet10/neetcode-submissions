class Solution:
    def findMin(self, nums: List[int]) -> int:

        if len(nums) == 1:
            return nums[0]

        left = 0
        right = len(nums)-1
        i = (right+left)//2
        
        while i >= 0 and i < len(nums):

            i = (right+left)//2

            if nums[i] <= nums[-1]:
                if i > 0 and nums[i-1] > nums[i]:
                    return nums[i]
                elif i == 0 and nums[-1] > nums[i]:
                    return nums[i]
                else:
                    right = i

            else:
                left = i + 1


