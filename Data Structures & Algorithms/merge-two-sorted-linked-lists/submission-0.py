# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        #first = list1
        #second = list2
        
        dummy = ListNode()
        tail = dummy
        while list1 and list2: #while tail:
            if list1.val < list2.val:
                tail.next = list1
                list1  = list1.next
            else:
                tail.next = list2
                list2 = list2.next

            tail = tail.next #we add node

        #check for leftover
        if list1:
            tail.next = list1
        if list2:
            tail.next = list2
        
        return dummy.next