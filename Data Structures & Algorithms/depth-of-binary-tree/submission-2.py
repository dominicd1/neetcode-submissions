# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:

        parent_stack = []
        node = root
        depth = 1
        max_depth = 0
        visited = set()


        if root is None:
            return 0
        elif root.left is None and root.right is None:
            return depth

        while True:
            if (node.left and node.left not in visited or node.right and node.right not in visited):
                prev = node
                if node.left and node.left not in visited:
                    node = node.left
                    
                elif node.right and node.right not in visited:
                    node = node.right
                
                parent_stack.append(prev)
                visited.add(node)
                depth+=1
                if (depth > max_depth):
                    max_depth = depth
            else:
                if (parent_stack):
                    node = parent_stack[-1]
                    parent_stack.pop()
                    depth -=1
                else:
                    break
        
            print(f"node: {node.val}, depth: {depth}")
            
        return max_depth
                

            