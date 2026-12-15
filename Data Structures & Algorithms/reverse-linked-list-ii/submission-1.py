# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:

        if left == right:
            return head
        
        prev = None
        curr = head
        count = 1

        while curr:

            if count == left:
                x = prev
                y = curr

            if count > left and count <= right:

                nxt = curr.next
                curr.next = prev
                prev = curr
                curr = nxt

            elif count == right+1:
                # break
                if x:
                    x.next = prev
                y.next = curr
                break
            
            else:
                prev = curr
                curr = curr.next

            count += 1

        if left == 1 and curr:
            return prev
        if left == 1 and count == right + 1 and curr == None:
            y.next = None
            return prev
        if count == right + 1:
            x.next = prev
            y.next = curr
        return head