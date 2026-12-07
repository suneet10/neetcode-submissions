"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:

        if not node:
            return None

        q1 = [node]

        dic = {}

        while q1 != []:

            q2 = []

            for i in q1:

                if i not in dic:
                    node1 = Node(i.val,[])
                    dic[i] = node1
                    for j in i.neighbors:
                        q2.append(j)

            q1 = q2

        for i in dic:
            for j in i.neighbors:
                dic[i].neighbors.append(dic[j])

        for i in dic:
            return dic[i]



        