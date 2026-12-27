class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        
        running_total = 0
        count = 0
        dic = {0:1}

        for i in nums:

            running_total += i

            if running_total-k in dic:
                count += dic[running_total-k]

            if running_total not in dic:
                dic[running_total] = 0
            dic[running_total] += 1

        return count

