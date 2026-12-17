# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:

        def recur(lf: Optional[TreeNode], rh: Optional[TreeNode]):
            if lf == None and rh == None:
                return True
            if lf == None or rh == None:
                return False
            if lf.val != rh.val:
                return False
            return self.isSameTree(lf.left,rh.left) & self.isSameTree(lf.right,rh.right)

        if not recur(p,q):
            return False
        return True