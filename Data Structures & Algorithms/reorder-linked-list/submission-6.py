# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head or not head.next:
            return

        slow = fast = head
        while(fast and fast.next):
            slow = slow.next
            fast = fast.next.next

        left_head = head
        left_tail = slow
        right_head = right_curr = slow.next
        prev = slow.next = None

        while(right_curr):
            next = right_curr.next
            right_curr.next = prev
            prev = right_curr
            right_curr = next
            if right_curr:
                right_head = right_curr
        
        left_curr, right_curr = left_head, right_head

        while(right_curr):
            left_next, right_next = left_curr.next, right_curr.next
            left_curr.next = right_curr
            right_curr.next = left_next

            left_curr, right_curr = left_next, right_next
