class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        arr = [0] * 3

        for i in nums:
            arr[i] += 1

        j = 0
        i = 0

        while i < len(nums):
            while arr[j] != 0:
                nums[i] = j
                arr[j] -= 1
                i += 1
            j += 1
            
