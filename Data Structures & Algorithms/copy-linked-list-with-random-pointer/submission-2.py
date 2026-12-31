"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if not head:
            return None

        node_dict = {}
        og_node = head
        while(og_node):
            node_dict[og_node] = Node(og_node.val)
            og_node = og_node.next
        
        og_node = head
        while(og_node):
            new_node = node_dict[og_node]
            new_node.next = node_dict.get(og_node.next)
            new_node.random = node_dict.get(og_node.random)
            og_node = og_node.next
        
        return node_dict.get(head)
        