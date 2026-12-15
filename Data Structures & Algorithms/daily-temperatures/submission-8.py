class Solution:
    def dailyTemperatures(self, temps: List[int]) -> List[int]:

        ans = [0] * len(temps)
        stack = []
        
        for i in range(len(temps)):

            if stack == [] or temps[stack[-1]] >= temps[i]:

                stack.append(i)

            else:

                count = 0

                while stack != [] and temps[stack[-1]] < temps[i]:

                    x = stack.pop()
                    ans[x] = i-x

                stack.append(i)

        return ans
