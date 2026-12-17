# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
            fast = head #head.next
            slow = head

            while fast and fast.next:
                fast = fast.next.next
                slow = slow.next
            
            second = slow.next 
            slow.next = None
            prev = None
            while second:
                temp = second.next
                second.next = prev
                prev = second
                second = temp
            
            first = head
            second = prev
            while second:
                tmp_1 = first.next
                tmp_2 = second.next
                first.next = second
                second.next = tmp_1
                first = tmp_1
                second = tmp_2




            
                
