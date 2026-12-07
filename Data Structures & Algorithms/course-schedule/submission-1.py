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

        dic2 = {}

        while dic2 != dic1:
            # print("While",dic1)
            dic2 = dic1.copy()
            # print(dic2,dic1)

            for i in dic1:
                # print("For 1")

                flag = True

                if dic1[i] != 'Done':
                    for j in dic1[i]:
                        if arr[j] == 0:
                            flag = False
                            break
                    
                if flag == True:
                    arr[i] = 1
                    dic1[i] = "Done"

        # print(arr,dic1)

        if 0 in arr:
            return False
        return True





