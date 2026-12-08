class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        prod = 1
        zero = False
        count_zero = 0
        
        for i in nums:
            if i != 0:
                prod *= i
            else:
                count_zero += 1
                zero = True

        ans = []

        for i in nums:
            if not zero:
                ans.append(prod//i)
            else:
                if i == 0:
                    ans.append(prod)
                else:
                    ans.append(0)

        if count_zero > 1:
            return [0]*len(nums)
        return ans
