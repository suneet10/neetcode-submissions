class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        if len(nums) == 1:
            return nums
        if len(nums) == 2 and nums[0] > nums[1]:
            temp = nums[1]
            nums[1] = nums[0]
            nums[0] = temp
            return nums

        first = 0
        second = len(nums)-1
        mid = 1
        flag1,flag2 = False,False
        
        while mid < second:

            if nums[first] == 0:
                first += 1
            
            if nums[second] == 2:
                second -= 1

            if nums[mid] == 1:
                mid += 1
            
            if nums[mid] == 0:
                temp = nums[first]
                nums[first] = nums[mid]
                nums[mid] = temp

            elif nums[mid] == 2:
                temp = nums[second]
                nums[second] = nums[mid]
                nums[mid] = temp



            
