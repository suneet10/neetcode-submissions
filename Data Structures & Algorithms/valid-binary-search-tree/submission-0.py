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

            if node.left:
                return dfs(node.left,mini,node.val)

            if node.right:
                return dfs(node.right,node.val,maxi)

            return True

        return dfs(root,float('-inf'),float('inf'))
        