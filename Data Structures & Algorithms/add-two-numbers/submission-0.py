# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        #1-->2-->3 : 321
    
        sum = 0
        sum_head = ListNode()
        sum_node = sum_head
        i = l1
        j = l2
        k = 0
        while i is not None or j is not None:
            if (i is not None):
                sum += i.val
                i = i.next
            if (j is not None):
                sum +=  j.val
                j = j.next
            
            sum_node.val = sum % 10
            if (sum //10 > 0):
                
                sum = 1
            else:
                sum = 0
            print(sum_node.val)

            if ((i is not None or j is not None)):
                sum_node.next = ListNode()
                sum_node = sum_node.next
            elif (sum != 0):
                sum_node.next = ListNode(sum)
            k+=1

        return sum_head

        