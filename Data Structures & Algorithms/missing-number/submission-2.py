class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        
        ans = 0

        for i in nums:

            ans ^= i

        for j in range(len(nums)+1):

            ans ^= j

        return ans