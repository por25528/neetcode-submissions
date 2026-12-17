# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        level = []

        def preorder(node, floor):
            if node is None:
                return
            if floor == len(level):
                level.append([])
            level[floor].append(node.val)
            preorder(node.left,floor + 1)
            preorder(node.right,floor + 1)
            return
        preorder(root,0)
        
        return level

        