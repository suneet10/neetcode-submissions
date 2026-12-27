class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        
        i = 1
        j = 1

        while i < len(nums) and j < len(nums):

            if nums[i] > nums[i-1]:
                i += 1

            else:
                j = i + 1
                while j < len(nums):
                    if nums[j] > nums[i-1]:
                        nums[i],nums[j] = nums[j],nums[i]
                        i += 1
                        break
                    else:
                        j += 1

        return i