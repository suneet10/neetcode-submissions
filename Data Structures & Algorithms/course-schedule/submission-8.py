class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        
        arr = [0] * numCourses

        dic = {}
        dic2 = {}

        for i in prerequisites:
            if i[0] not in dic:
                dic[i[0]] = []
            dic[i[0]].append(i[1])
            if i[1] not in dic2:
                dic2[i[1]] = []
            dic2[i[1]].append(i[0])

        print(dic,dic2)

        q = []

        for i in range(len(arr)):
            if i not in dic:
                arr[i] = 1
                q.append(i)

        if 0 not in arr:
            return True

        while q != []:

            x = q.pop()
            print(x)

            if x not in dic2:
                continue

            for i in dic2[x]:

                flag = True

                if arr[i] == 1:
                    continue

                for j in dic[i]:

                    if arr[j] == 0:
                        flag = False
                        break

                if flag == True:
                    arr[i] = 1
                    q.append(i)

            if 0 not in arr:
                return True

        return False