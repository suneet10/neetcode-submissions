class Solution:
    def canJump(self, nums: List[int]) -> bool:
        
        arr = [None] * len(nums)

        arr[-1] = True

        if arr[0]:
            return True

        for i in range(len(nums)-2,-1,-1):
            if i+nums[i] >= len(nums)-1:
                arr[i] = True
                continue

            if nums[i] == 0 or arr[i+nums[i]] == False:
                arr[i] = False
                continue

            temp = nums[i]

            while temp > 0:

                if arr[i+temp]:
                    arr[i] = True
                    break
                temp -= 1
            if temp == 0:
                arr[i] = False

        if arr[0]:
            return True            
        return False

        