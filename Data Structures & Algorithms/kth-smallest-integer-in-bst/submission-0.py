# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        
        def trav(node,arr):

            if node.left:
                arr = trav(node.left,arr)

            arr.append(node.val)

            if node.right:

                arr = trav(node.right,arr)

            return arr


        a = trav(root,[])

        return a[k-1]
