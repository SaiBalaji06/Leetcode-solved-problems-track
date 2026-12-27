# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
        def arr_to_tree(inorder_start, inorder_end, preorder_start, preorder_end, hm, root):
            if inorder_start > inorder_end:
                return None
            
            root = TreeNode(preorder[preorder_start])
            
            root.left = arr_to_tree(inorder_start, hm[preorder[preorder_start]] - 1, preorder_start + 1, (hm[preorder[preorder_start]] - inorder_start) + preorder_start, hm, root)

            root.right = arr_to_tree(hm[preorder[preorder_start]] + 1, inorder_end, (hm[preorder[preorder_start]] - inorder_start) + preorder_start + 1, preorder_end, hm, root)
            
            return root

        hm = {ele:i for i, ele in enumerate(inorder)}
        
        return arr_to_tree(0, len(inorder) - 1, 0, len(preorder) - 1, hm, None)
