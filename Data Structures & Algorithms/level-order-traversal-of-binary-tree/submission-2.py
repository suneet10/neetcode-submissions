# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        ans = []
        q = [[root,0]]
        level = 0

        def trav(node,level):

            if node:
                if len(ans) <= level:
                    ans.append([])
                ans[level].append(node.val)
                q.append([node.left,level+1])
                q.append([node.right,level+1])

        i = 0

        while i < len(q):
            trav(q[i][0],q[i][1])
            i += 1

        return ans