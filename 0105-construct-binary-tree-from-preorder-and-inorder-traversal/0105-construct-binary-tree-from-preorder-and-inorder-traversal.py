# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
        def divide_arr(preorder, inorder, root):
            if not inorder:
                return None
            
            hm = {}
            for i, ele in enumerate(inorder):
                if ele not in hm:
                    hm[ele] = i
                    
            root = TreeNode(preorder[0])
            
            left = divide_arr(preorder[1:hm[preorder[0]] + 1], inorder[:hm[preorder[0]]], root)
            right = divide_arr(preorder[hm[preorder[0]] + 1:], inorder[hm[preorder[0]] + 1:], root)
            
            root.left = left
            root.right = right
            
            return root
        
        return divide_arr(preorder, inorder, None)
