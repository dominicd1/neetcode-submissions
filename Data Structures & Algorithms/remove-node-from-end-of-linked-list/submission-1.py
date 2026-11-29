# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        i = 0
        node = head
        prev = None
        k = 0

        while node is not None:
            k += 1
            node = node.next

        node = head
        k -= n 
        print (k)

        while (node.next is not None and i < k):
            prev = node
            node = node.next
            i += 1
        
        
        

        if (node.next is None):
            future = None
        else:
            future = node.next

        if prev is None:
            return future

        prev.next = future
        return head
        
        

        