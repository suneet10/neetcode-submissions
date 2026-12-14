# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:

        if not head or not head.next:
            return head

        curr = head.next
        prev = head
        prev.next = None
        print(curr.val)

        while curr.next:
            print(curr.val)
            nex = curr.next
            curr.next = prev
            prev = curr
            curr = nex

        curr.next = prev

        return curr
