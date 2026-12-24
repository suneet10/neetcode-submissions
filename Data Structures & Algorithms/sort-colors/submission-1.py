class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        
        arr0 = []
        arr1 = []
        arr2 = []

        for i in nums:

            if i == 0:
                arr0.append(i)
            elif i == 1:
                arr1.append(i)
            else:
                arr2.append(i)
            
        nums[:] = arr0 + arr1 + arr2

