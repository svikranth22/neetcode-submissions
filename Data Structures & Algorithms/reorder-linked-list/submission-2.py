# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head or not head.next:
            return

        curr = head
        size = 0
        while(curr):
            curr = curr.next
            size += 1
        
        split = size//2
        left_head = head
        left_tail = head
        for i in range(split):
            left_tail = left_tail.next
        
        right_head = left_tail.next
        left_tail.next = None

        prev, curr = None, right_head
        while(curr):
            temp = curr.next
            curr.next = prev
            prev = curr

            if not temp:
                right_head = curr
            curr = temp

        left_curr, right_curr = left_head, right_head

        while(right_curr):
            left_next = left_curr.next
            left_curr.next = right_curr

            right_next = right_curr.next
            right_curr.next = left_next

            left_curr = left_next
            right_curr = right_next

        
        #print(head.val, head.next.val, head.next.next.val, head.next.next.next.val)
        