# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        if not head:
            return None
        
        dummy = ListNode(0, head)
        prevGroupEnd = dummy
        while True:
            curGroupStart = prevGroupEnd.next
            cur = prevGroupEnd
            l = 0
            while cur and l < k:
                cur = cur.next
                l += 1
            if not cur:
                break
            kth = cur
            
            nextGroupStart = kth.next
            cur = curGroupStart
            prev = nextGroupStart
            while cur != nextGroupStart:
                tmp = cur.next
                cur.next = prev
                prev = cur
                cur = tmp
            
            prevGroupEnd.next = prev
            prevGroupEnd = curGroupStart
        
        return dummy.next




        
