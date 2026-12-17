# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if root is None:
            return
        def recur(p,subp):
            if p is None and subp is None:
                return True
            if p is None or subp is None or p.val != subp.val:
                return False
            return recur(p.left,subp.left) and recur(p.right,subp.right)
            
        if recur(root,subRoot):
            return True
        if self.isSubtree(root.left,subRoot) or self.isSubtree(root.right,subRoot):
            return True
        

        return False
        