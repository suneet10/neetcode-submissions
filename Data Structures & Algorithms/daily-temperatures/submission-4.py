class Solution:
    def dailyTemperatures(self, temps: List[int]) -> List[int]:
        
        ans = [0] * len(temps)

        stack = []

        for i in range(len(temps)):
            
            if stack == [] or stack[-1] >= temps[i]:

                stack.append(temps[i])

            else:

                count = 0
                temp = i
                while stack != [] and stack[-1] < temps[i]:
                    temp -= 1
                    count += max(1,ans[temp])
                    if ans[temp] == 0:
                        ans[temp] = count
                        stack.pop()
                stack.append(temps[i])

        return ans



