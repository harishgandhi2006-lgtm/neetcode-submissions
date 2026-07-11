# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow = head
        fast = head 
        
        dummy = ListNode(0)
        tail = dummy 
        
        
        while fast and fast.next is not None:
            slow =slow.next
            fast = fast.next.next
        
        curr = slow.next
        slow.next = None
        prev = None 
        while curr:
            next_node = curr.next  
            curr.next = prev       
            prev = curr            
            curr = next_node       
        
        #implementing the merging aspect
        p1 = head 
        p2 = prev
        while p1 is not None and p2 is not None:
            temp1 = p1.next
            temp2 = p2.next
            p1.next = p2
            p2.next = temp1
            p1 = temp1
            p2 = temp2
        
        
        
