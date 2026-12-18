class Solution:
    def findMin(self, nums: List[int]) -> int:

        # if len(nums) == 1:
        #     return nums[0]

        left = 0
        right = len(nums)-1
        i = (right+left)//2
        
        while left != right:

            i = (right+left)//2

            if nums[i] <= nums[-1]:
                right = i

            else:
                left = i + 1

        return nums[left]


