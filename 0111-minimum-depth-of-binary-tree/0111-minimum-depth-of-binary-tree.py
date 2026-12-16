# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def minDepth(self, root: TreeNode | None) -> int:
        if root is None:
            return 0

        def dfs(root, cnt):
            nonlocal res
            if root.left is None and root.right is None:
                res = min(cnt, res)
                return

            if root.left:
                dfs(root.left, cnt + 1)
            if root.right:
                dfs(root.right, cnt + 1)
        
        res = float("inf")
        dfs(root, 1)
        
        return res
            
        