# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:

        #initialize two pointers
        i = head
        j = head

        #while both of the pointers have not ran off the end of the list
        while (j is not None and i is not None and j.next is not None):

            #slow pointer and fast pointer
            i =i.next
            j=  j.next.next

            #if the fast pointer somehow reaches the slow pointer, there must be a cycle
            if i == j:
                return True
            
        #otherwise, return false
        return False
        
