# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        def path_search(temp, search_node):
            path_arr = []
            while temp:
                if temp == search_node:
                    path_arr.append(temp)
                    break
                
                path_arr.append(temp)

                if temp.val > search_node.val:
                    temp = temp.left
                else:
                    temp = temp.right
                
            return path_arr
        
        p_arr = path_search(root, p)
        q_arr = path_search(root, q)

        if len(p_arr) < len(q_arr):
            p_arr = p_arr + ([None] * (len(q_arr) - len(p_arr)))
        else:
            q_arr = q_arr + ([None] * (len(p_arr) - len(q_arr)))

        i = 0
        j = 0
        while i < len(p_arr) and j < len(q_arr):
            if p_arr[i] != q_arr[j]:
                return p_arr[i - 1]
            i += 1
            j += 1
        
        