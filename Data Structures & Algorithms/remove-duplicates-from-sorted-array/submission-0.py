class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        
        dic = {}
        i = 0
        
        
        while i < len(nums):
            if nums[i] in dic:
                nums.pop(i)
            else:
                dic[nums[i]] = 1
                i += 1

        return len(dic)
            
