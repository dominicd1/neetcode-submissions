# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        i = 1
        node = head
        prev = None
        k = 0

        #count the n nodes from the end
        #travel all the way to the end of list to get total count of list
       

        curr_node = head
        del_node = head
        

        #travel until you get to end of list
        while curr_node is not None:
            #keep of track of current node - n, once u get to the end, this will point to n from end
            if (i - n > 0):
            #keep track of previous and deletion node
                prev = del_node
                del_node = del_node.next
            i += 1
            curr_node = curr_node.next

        #deletion node should be the pointing at one you want to remove
        
        #check if the del node is at the end, if so, next node is none
        if del_node.next is None:
            future = None
        #reassign future to the next node
        else:
            future = del_node.next

        #check if del node is at the start, if so, then just return everything after it
        if prev is None:
            return future

        #set the previous node to point at the next valid node, replacing/deleting the current node
        prev.next = future
        return head
