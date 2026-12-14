# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:

        #stack to track ancestors
        parent_stack = []
        node = root
        depth = 1
        max_depth = 0
        visited = set()


        #handle base cases, if root is none or just a len of one
        if root is None:
            return 0
        elif root.left is None and root.right is None:
            return depth

        while True:
            if (node.left and node.left not in visited or node.right and node.right not in visited):
                #save parent node and add to parent stack
                prev = node
                parent_stack.append(prev)

                if node.left and node.left not in visited:
                    node = node.left
                    
                elif node.right and node.right not in visited:
                    node = node.right
                
                #increment and update d epth
                visited.add(node)
                depth+=1
                if (depth > max_depth):
                    max_depth = depth
                
                #if you hit a leaf node, backtrack to parent until you can move right or left, 
            else:
                if (parent_stack):
                    node = parent_stack[-1]
                    parent_stack.pop()
                    depth -=1
                else:
                    break
        
            print(f"node: {node.val}, depth: {depth}")
            
        return max_depth
                

            