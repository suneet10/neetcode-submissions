class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        if nums == []:
            return 0
        
        nums = sorted(nums)

        m_count = 1
        count = 1
        prev = nums[0]

        for i in range(1,len(nums)):

            if nums[i] == prev:
                continue
            
            if nums[i] == prev+1:
                count += 1
                prev = nums[i]

            else:
                m_count = max(count,m_count)
                prev = nums[i]
                count = 1

        m_count = max(count,m_count)

        return m_count