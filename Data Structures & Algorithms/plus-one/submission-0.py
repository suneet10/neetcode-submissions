class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:

        x = len(digits)

        num = 0

        for i in range(x):
            
            num += digits[0-i-1] * (10**i)
            
        num += 1
        ans = []

        for i in str(num):
            
            ans.append(int(i))
        
        return ans