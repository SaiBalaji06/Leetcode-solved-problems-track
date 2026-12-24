# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def hasPathSum(self, root: TreeNode | None, targetSum: int) -> bool:
        if root is None:
            return False

        def dfs(root, cnt, targetSum):
            if root.left is None and root.right is None:
                if cnt + root.val == targetSum:
                    return True
                return False
                    
            cnt += root.val

            left = right = False

            if root.left:
                left = dfs(root.left, cnt, targetSum)
            if root.right:
                right = dfs(root.right, cnt, targetSum)
                
            return left or right
        
        return dfs(root, 0, targetSum)
        