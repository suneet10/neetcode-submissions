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

            if nums[mid] < nums[first]:
                temp = nums[first]
                nums[first] = nums[mid]
                nums[mid] = temp
                flag1 = True

            elif nums[second] < nums[mid]:
                temp = nums[second]
                nums[second] = nums[mid]
                nums[mid] = temp
                flag2 = True
            
            else:
                if flag1:
                    first += 1
                    flag1 = False
                if flag2:
                    second -= 1
                    flag2 = False
                mid += 1



            
