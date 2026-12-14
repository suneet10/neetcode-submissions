class Solution:
    def isValid(self, s: str) -> bool:

        stack  = []
        
        valid = {")":"(","}":"{","]":"["}

        for i in s:
            # print(stack)
            if i in valid:
                if len(stack) == 0:
                    return False
                else:

                    if valid[i] != stack.pop():
                        return False

            else:
                stack.append(i)

        if len(stack) == 0:
            return True

        return False

