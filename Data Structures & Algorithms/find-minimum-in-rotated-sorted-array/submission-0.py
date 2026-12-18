class Solution:
    def findMin(self, nums: List[int]) -> int:

        ans = float('inf')
        
        for i in nums:

            ans = min(i,ans)

        return ans