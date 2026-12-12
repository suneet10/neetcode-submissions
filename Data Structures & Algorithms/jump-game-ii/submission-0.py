class Solution:
    def jump(self, nums: List[int]) -> int:
        
        arr = [float('inf')] * len(nums)

        arr[-1] = 0

        for i in range(len(nums)-2,-1,-1):

            if i+nums[i] >= len(nums)-1:
                arr[i] = min(1,arr[i])
                continue

            for j in range(nums[i],0,-1):
                arr[i] = min(arr[i],arr[j+i]+1)

        return arr[0]
