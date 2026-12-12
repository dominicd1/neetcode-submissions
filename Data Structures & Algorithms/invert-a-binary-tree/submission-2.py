# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        new_root = root
        node = root
        
        new_node = new_root
        
        
        if node is None:
            return None

        if node.right is None and node.left is None:
            return node

        k = 0

        parent_stack = []
        visited = set()

        while True:
            
        #flip all the children before you flip ancestors

        #keep track of which ancestor is the current ancestor, backtrack when flip is complete


            #if both the right and left side are none, then you hit a leaf node
            if (node.right is None and node.left is None):
                node = parent_stack[-1]
                parent_stack.pop()
            
            #otherwise, keep going deeper right/left
            elif(node.right is not None and node.right not in visited):
                parent_stack.append(node)
                node = node.right
                visited.add(node)
            
            elif(node.left is not None and node.left not in visited):
                parent_stack.append(node)
                node = node.left
                visited.add(node)
            

            #if both nodes right and left have been visited already, then perform swap
            elif (node.right in visited and node.left in visited):
                #perform swap
                node_right = node.right
                node_left = node.left
                node.left = node_right
                node.right = node_left
                if (parent_stack):
                    node = parent_stack[-1]
                    parent_stack.pop()
                else:
                    break
            
            elif(node.right is None and node.left in visited or node.left is None and node.right in visited):

                 if (node.right is None):
                    node_left = node.left
                    node.left = None
                    node.right = node_left
                 elif (node.left is None):
                    node_right = node.right
                    node.right = None
                    node.left = node_right
                 if (parent_stack):
                    node = parent_stack[-1]
                    parent_stack.pop()
                 else:
                    break

            # print(node.val)
            # print([n.val for n in parent_stack])
            
        
            
        

        return root
        
        #.....4.....   
        #..2.....7..
        #1...3..6..9.

        #.....4.....
        #..7.....2..
        #6...9..3..1.

        #[4,7,2,6,9,3,1]

        #[4,7,2,9,6,3,1]

        