# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:
        def check_bst(root, min_val, max_val):
            if root is None:
                return True
            
            if root.val <= min_val or root.val >= max_val:
                return False
            
            left = check_bst(root.left, min_val, root.val)
            right = check_bst(root.right, root.val, max_val)
            return left and right
        
        return check_bst(root, float("-inf"), float("inf"))

        # if root is None:
        #     return False
        # def check_bst(root):
        #     if root is None:
        #         return True

        #     left = check_bst(root.left)
        #     right = check_bst(root.right)
        #     if left and right:
        #         flag_left = False
        #         flag_right = False
        #         if root.left or root.right:
        #             if root.left:
        #                 if root.val <= root.left.val:
        #                     flag_left = False
        #                 else:
        #                     flag_left = True
        #             else:
        #                 flag_left = True
                    
        #             if root.right:
        #                 if root.val >= root.right.val:
        #                     flag_right = False
        #                 else:
        #                     flag_right = True
        #             else:
        #                 flag_right = True
                        
        #             if flag_left and flag_right:
        #                 return True
        #             else:
        #                 return False
        #         return True
        #     else:
        #         return False
        
        # def traverse(root):
        #     if root is None:
        #         return True 
        #     traverse(root.left)
        #     arr.append(root.val)
        #     traverse(root.right)
        
        # def verify_bst(arr):
        #     pre = float("-inf")
        #     for ele in arr:
        #         if ele > pre:
        #             pre = ele
        #         else:
        #             return False
        #     return True
        
        # res1 = check_bst(root)
        
        # arr = []
        # traverse(root)

        # res2 = verify_bst(arr)

        # if res1 and res2:
        #     return True
        # return False            

            
        