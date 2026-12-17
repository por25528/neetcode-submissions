# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        reverse = []
        current_node = head
        while current_node:
            reverse.append(current_node.val)
            current_node = current_node.next

        reverse.reverse()
        
        dummy = ListNode(0)
        current = dummy
        for val in reverse:
            current.next = ListNode(val) #current.val = val
            current = current.next
        
        return dummy.next