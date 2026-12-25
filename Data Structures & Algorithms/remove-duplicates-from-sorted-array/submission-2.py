class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        
        if len(nums) == 1:
            return nums

        i = 1

        while i < len(nums)-1 and nums[i] >= nums[i-1]:

            if nums[i] == nums[i-1]:
                temp = nums.pop(i)
                nums.append(temp)
            else:
                i += 1

        return i