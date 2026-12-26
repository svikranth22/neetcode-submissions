# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if (head == None):
            return head
        prev_node = None
        
        while (True):
            print(f"hello")
            next_node = head.next
            head.next = prev_node
            prev_node = head
            if (next_node == None):
                break
            head = next_node
            
        return head

        