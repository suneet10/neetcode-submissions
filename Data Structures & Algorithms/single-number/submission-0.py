class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        
        arr = set()

        for i in nums:

            if i not in arr:
                arr.add(i)
            else:
                arr.remove(i)

        return arr.pop()