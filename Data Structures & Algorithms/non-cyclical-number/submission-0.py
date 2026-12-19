class Solution:
    def isHappy(self, x: int) -> bool:

        dic = {}

        while x != 1:

            if x in dic:
                break
            dic[x] = 0

            temp = 0
            print(x)

            for i in str(x):
                print(i)
                temp += int(i) * int(i)

            x = temp

        if x == 1:
            return True
        return False