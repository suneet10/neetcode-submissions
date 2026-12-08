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

        if count_zero > 1:
            return [0]*len(nums)

        if zero:
            ans = []
            for i in nums:
                if i == 0:
                    ans.append(prod)
                else:
                    ans.append(0)

            return ans

        arr1 = [0] * len(nums)
        arr1[0] = 1
        for i in range(1,len(nums)):
            arr1[i] = arr1[i-1] * nums[i-1]

        arr2 = [0] * len(nums)
        arr2[-1] = 1
        for i in range(len(nums)-2,-1,-1):
            arr2[i] = arr2[i+1] * nums[i+1]

        ans = [0] * len(nums)

        for i in range(len(nums)):
            ans[i] = arr1[i] * arr2[i]

        return ans
