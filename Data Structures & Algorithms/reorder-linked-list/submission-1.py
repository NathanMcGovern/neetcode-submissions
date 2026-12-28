# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # Find middle
        slow, fast = head, head.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        # Reverse second half
        second = slow.next
        prev = slow.next = None

        while second:
            temp = second.next
            second.next = prev
            prev = second
            second = temp
            
        # Merge both 
        first, second = head, prev

        while first and second:
            temp1, temp2 = first.next, second.next
            first.next = second
            second.next = temp1
            first, second = temp1, temp2
        
          # cur = head
        # while cur is not None:
        #     if cur.next is None:
        #         break
        #     walker = cur

        #     last = head
        #     while(walker.next.next is not None):
        #         walker = walker.next
        #     last = walker.next
        #     walker.next = None

        #     temp = cur.next
        #     cur.next = last
        #     last.next = temp
        #     cur = cur.next.next

        
      