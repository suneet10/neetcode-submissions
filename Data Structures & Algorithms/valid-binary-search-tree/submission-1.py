# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:

        def dfs(node,mini,maxi):
            
            if node.val <= mini or node.val >= maxi:
                return False

            a,b = True,True

            if node.left:
                a = dfs(node.left,mini,node.val)

            if node.right:
                b = dfs(node.right,node.val,maxi)

            if a and b:
                return True

            return False

        return dfs(root,float('-inf'),float('inf'))
        