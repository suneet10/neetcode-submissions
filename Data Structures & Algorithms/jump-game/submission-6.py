class Solution:
    def canJump(self, nums: List[int]) -> bool:

        last = len(nums)-1

        if last == 0:
            return True

        for i in range(len(nums)-2,-1,-1):
            # print(arr)
            if i+nums[i] >= len(nums)-1 or i+nums[i] >= last:
                last = i


        if last == 0:
            return True
        return False

        