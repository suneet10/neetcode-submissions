class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        nums = sorted(nums)

        print(nums)

        m_count = 1
        count = 1
        prev = nums[0]

        for i in range(1,len(nums)):
            print(nums[i],count,m_count)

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