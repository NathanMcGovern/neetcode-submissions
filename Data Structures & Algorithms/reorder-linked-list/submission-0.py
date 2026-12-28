# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        cur = head
        while cur is not None:
            if cur.next is None:
                break
            walker = cur

            last = head
            while(walker.next.next is not None):
                walker = walker.next
            last = walker.next
            walker.next = None

            temp = cur.next
            cur.next = last
            last.next = temp
            cur = cur.next.next

        