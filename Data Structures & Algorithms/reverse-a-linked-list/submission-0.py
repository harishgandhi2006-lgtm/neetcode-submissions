# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # Initialize our two pointer system
        prev = None
        curr = head
        
        # Walk forward until our scout steps off the board
        while curr is not None:
            next_node = curr.next  # 1. Save the rest of the train (bookmark)
            curr.next = prev       # 2. Flip the connection backward
            prev = curr            # 3. Step prev forward onto the current node
            curr = next_node       # 4. Step curr forward onto the bookmark
            
        # prev is now standing on the new front of the list
        return prev