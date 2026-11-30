"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if head is None:
            return None
        new_head = Node(head.val)

        #[[3,null],[7,3],[4,0],[5,1]]
        node = new_head
        node_orig = head.next

        #wire up the correct order
        #hashmap the index to a value
        i = 0
        random_idx = {}
        random_idx[head] = new_head

        while node_orig is not None:
            node.next = Node(node_orig.val)
            node = node.next
            #map the original node to the new node
            random_idx[node_orig] = node
            node_orig = node_orig.next
            i += 1
            
        

        node_orig = head
        node = new_head
        i = 0
        while node_orig is not None:
            random = node_orig.random
            if random is not None:
                node.random = random_idx[random]
            node_orig = node_orig.next
            node = node.next
        
        return new_head