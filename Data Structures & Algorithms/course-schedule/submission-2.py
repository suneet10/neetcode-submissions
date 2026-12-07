class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        
        arr = [0] * numCourses

        dic1 = {}

        for i in prerequisites:

            if i[0] not in dic1:
                dic1[i[0]] = []
            dic1[i[0]].append(i[1])

        for i in range(len(arr)):
            if i not in dic1:
                arr[i] = 1

        flag2 = True

        while flag2 == True:
            
            flag2 = False

            for i in dic1:
                # print("For 1")

                flag = True

                for j in dic1[i]:
                    if arr[j] == 0:
                        flag = False
                        break
                    
                if flag == True:
                    if arr[i] != 1:
                        arr[i] = 1
                        flag2 = True

        # print(arr,dic1)

        if 0 in arr:
            return False
        return True





