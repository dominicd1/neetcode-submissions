# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        #looks like a reordering by sliding window
        #0-->1-->2-->3-->4-->5-->6
        #0-->1-->2-->3-->none<--4<--5<--6
        if head is None:
            return None
    
        
        new_head = head
        node = new_head
        i = head.next
        first_half = []
        second_half = []

        fast = head
        slow = head
        mid = 0 
        while(fast is not None and fast.next is not None):
            fast = fast.next.next
            slow = slow.next
            mid+=1
        
        while(i is not None):
            if (len(first_half) < mid - 1):
                first_half.append(i.val)
            else:
                second_half.append(i.val)
            i = i.next
        
        f = 0
        s = len(second_half) - 1

        print (first_half)
        print (second_half)
        while (f < len(first_half) or s >= 0):
            if (s >= 0):
                node.next.val = second_half[s] 
                s-=1 
                node = node.next
            if (f < len(first_half)):
                node.next.val = first_half[f] 
                f+=1
                node = node.next
            
          
        
        
            

        


        