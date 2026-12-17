# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if not subRoot: return True
        if not root: return False

        if self.sameTree(root,subRoot): #need to add self
            return True

        return self.isSubtree(root.left,subRoot) or self.isSubtree(root.right,subRoot)

    def sameTree(self,l,r):
        if not r and not l:
            return True
        if r and l and r.val == l.val:
            return self.sameTree(l.left,r.left) and self.sameTree(l.right,r.right)
        
        return False
        #     return True
        # return self.sameTree(l.left,r.left) and self.sameTree(l.right,r.right)