# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next c

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        walker, count = head, 0

        if head is None or head.next is None:
            return None

        while walker is not None:
            count += 1
            walker = walker.next
        
        cur, walker = 0, head
        if count - cur == n:
            head = head.next
            return head
    
        while walker is not None and walker.next is not None:
            if count-(cur+1) == n:
                walker.next = walker.next.next
                print(head.val)

            cur += 1
            walker = walker.next

        return head
