# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        curr1, curr2 = l1, l2
        dummy = ListNode()
        curr3 = dummy
        carryover = 0

        while(curr1 or curr2):

            val1 = curr1.val if curr1 else 0
            val2 = curr2.val if curr2 else 0

            temp_sum = (val1 + val2 + carryover)
            
            carryover = 0
            if temp_sum >= 10:
                temp_sum -= 10
                carryover = 1
            
            curr3.next = ListNode(temp_sum)

            curr1 = curr1.next if curr1 else None
            curr2 = curr2.next if curr2 else None
            curr3 = curr3.next
        
        if carryover:
            curr3.next = ListNode(carryover)
        
        return dummy.next
