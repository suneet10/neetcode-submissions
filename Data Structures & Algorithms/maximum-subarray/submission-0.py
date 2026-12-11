class Solution:
    def maxSubArray(self, nums: List[int]) -> int:

        m_sum = float('-inf')
        
        for i in range(len(nums)):
            curr_sum = 0
            for j in range(i,len(nums)):
                curr_sum += nums[j]
                m_sum = max(curr_sum,m_sum)

        return m_sum
                