class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:

        count = 0
        
        for i in range(len(nums)):
            for j in range(1,len(nums)):

                if sum(nums[i:j+1]) == k:

                    count += 1

        return count+1
