# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        L, R = head, head

        for _ in range(n):
            R = R.next
        
        if not R:
            return head.next
        
        while(R and R.next):
            L, R = L.next, R.next
        
        L.next = L.next.next
        return head
