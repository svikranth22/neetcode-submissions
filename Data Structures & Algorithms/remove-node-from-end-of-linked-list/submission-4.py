# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        sz = 1
        curr = head
        while(curr and curr.next):
            sz += 2
            curr = curr.next.next
        if not curr:
            sz -= 1

        if sz == 1:
            return None
        rm = sz - n

        if rm == 0:
            return head.next

        prev = head
        for i in range(rm-1):
            prev = prev.next
        
        prev.next = prev.next.next if prev.next else None
        return head
