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

        l1 = len(p_arr)
        l2 = len(q_arr) 

        if len(p_arr) < len(q_arr):
            p_arr = p_arr + ([None] * (l2 - l1))
        else:
            q_arr = q_arr + ([None] * (l1 - l2))

        for node1 in p_arr:
            if node1:
                print(node1.val, end = " ")
            else:
                print("None", end = " ")
        print()
        for node2 in q_arr:
            if node2:
                print(node2.val, end = " ")
            else:
                print("None")
        
        

        i = 0
        j = 0
        while i < len(p_arr) and j < len(q_arr):
            if p_arr[i] != q_arr[j]:
                return p_arr[i - 1]
            i += 1
            j += 1
        
        