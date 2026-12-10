class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        dic = {}

        for i in nums:
            if i not in dic:
                dic[i] = 0

        m_count = 0

        for i in nums:
            if i-1 not in dic:
                j = i
                count = 1
                while True:
                    if j + 1 in dic:
                        count += 1
                        j += 1

                    else:
                        m_count = max(m_count,count)
                        break

        return m_count





