# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:

        if left == right:
            return head
        
        def reverse(head,end):

            prev = None
            curr = head

            while curr != end:
                
                nxt = curr.next
                curr.next = prev
                prev = curr
                curr = nxt

            return prev,head

        start = None
        end = None
        count = 1
        curr = head

        while curr:
            if left > 1 and count == left - 1:
                start = curr
            if count == right:
                end = curr.next
            count += 1
            curr = curr.next

        if start:
            new_head,new_end = reverse(start.next,end)
        else:
            new_head,new_end = reverse(head,end)

        if start:
            start.next = new_head
        else:
            head = new_head

        new_end.next = end
        
        return head
