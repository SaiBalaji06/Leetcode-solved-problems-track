# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def kthSmallest(self, root: TreeNode | None, k: int) -> int:
        def traverse_bst(root, k):
            nonlocal cnt
            if root is None:
                return
            left = traverse_bst(root.left, k)
            if root:
                cnt += 1
                if cnt == k:
                    return root.val
            right = traverse_bst(root.right, k)
            
            return left or right
        
        cnt = 0
        res = traverse_bst(root, k)

        if res:
            return res
        return 0
        