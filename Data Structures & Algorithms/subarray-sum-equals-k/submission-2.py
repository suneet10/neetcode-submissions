class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:

        count = 0
        ss = 0
        
        for i in range(len(nums)):
            ss = 0
            for j in range(i,len(nums)):

                ss += nums[j]

                if ss == k:
                    count += 1

        return count
