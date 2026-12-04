# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        ans = []
        q = [root]
        level = 0

        def trav(node,level):

            if node:
                if len(ans) <= level:
                    ans.append([])
                ans[level].append(node.val)
                q.append(node.left)
                q.append(node.right)

        i = 0

        while i < len(q):

            level = math.floor(math.log2(i+1))
            trav(q[i],level)
            i += 1

        return ans