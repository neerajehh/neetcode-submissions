# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow = head 
        fast = head.next 
        while fast and fast.next: 
            slow = slow.next 
            fast = fast.next.next
        second = slow.next
        slow.next = None
        curr = second 
        prev = None 
        while curr: 
            temp = curr.next
            curr.next = prev
            prev = curr 
            curr = temp 
        second = prev 
        first = head
        while second: 
            temp,temp2 = first.next,second.next
            first.next = second 
            second.next= temp 
            first = temp 
            second = temp2
        


        

        