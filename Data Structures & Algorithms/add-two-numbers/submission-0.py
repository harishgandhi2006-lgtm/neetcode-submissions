class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(0)
        tail = dummy
        
        p1 = l1
        p2 = l2
        
        carry = 0
        
        while p1 is not None or p2 is not None or carry != 0:
            v1 = p1.val if p1 is not None else 0
            v2 = p2.val if p2 is not None else 0
            
            column_sum = v1 + v2 + carry
            
            carry = column_sum // 10
            
            digit_to_keep = column_sum % 10
            
            tail.next = ListNode(digit_to_keep)
            tail = tail.next
            
            if p1 is not None:
                p1 = p1.next
            if p2 is not None:
                p2 = p2.next
                
        return dummy.next