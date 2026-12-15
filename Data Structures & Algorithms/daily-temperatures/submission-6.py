class Solution:
    def dailyTemperatures(self, temps: List[int]) -> List[int]:

        ans = [0] * len(temps)
        stack = []
        
        for i in range(len(temps)):

            if stack == [] or stack[-1] >= temps[i]:

                stack.append(temps[i])

            else:

                count = 0

                while stack != [] and stack[-1] < temps[i]:
                    
                    count += 1
                    if ans[i-count] == 0:
                        x = stack.pop()
                        ans[i-count] = count

                stack.append(temps[i])

        return ans
