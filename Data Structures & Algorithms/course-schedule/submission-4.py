class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        
        arr = [0] * numCourses

        dic = {}

        for i in prerequisites:
            if i[0] not in dic:
                dic[i[0]] = []
            dic[i[0]].append(i[1])

        for i in range(len(arr)):
            if i not in dic:
                arr[i] = 1

        if 0 not in arr:
            return True

        while True:

            arr2 = arr[:]

            for i in dic:

                flag = True

                for j in dic[i]:

                    if arr[j] == 0:
                        flag = False
                        break

                if flag == True:
                    arr[i] = 1
            if arr2 == arr:
                return False

            if 0 not in arr:
                return True
