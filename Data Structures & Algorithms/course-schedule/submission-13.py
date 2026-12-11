class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:

        if prerequisites == []:
            return True
        
        arr = [0] * numCourses
        
        dic = {}
        dic1 = {}

        for i in prerequisites:
            
            x = dic.get(i[0],[])
            x.append(i[1])
            dic[i[0]] = x

            y = dic1.get(i[1],[])
            y.append(i[0])
            dic1[i[1]] = y

        q = []

        for i in range(len(arr)):

            if i not in dic:
                arr[i] = 1
                q.append(i)

        print(dic,dic1,arr)
        
        while q != []:

            temp = q.pop(0)

            for i in dic1.get(temp,[]):

                if arr[i] == 0:

                    flag = True
                    for j in dic[i]:
                        if arr[j] != 1:
                            flag = False
                    
                    if flag:
                        arr[i] = 1
                        q.append(i)

            if 0 not in arr:
                return True
        
        return False

            
