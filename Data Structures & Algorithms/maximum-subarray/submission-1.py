class Solution:
    def maxSubArray(self, nums: List[int]) -> int:

        m_sum = float('-inf')
        curr_sum = float('-inf')
        for i in range(len(nums)):

            if curr_sum < 0:
                curr_sum = nums[i]
            else:
                curr_sum += nums[i]

            m_sum = max(curr_sum,m_sum)

        return m_sum
                