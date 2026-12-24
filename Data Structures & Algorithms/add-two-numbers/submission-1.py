# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        
        def nodeToNumber(l1: Optional[ListNode]):
            cur = l1
            res = 0
            i = 0

            while cur:
                res += cur.val * (10**i)
                cur = cur.next
                i += 1
            
            return res 

        n1 = nodeToNumber(l1) 
        n2 = nodeToNumber(l2)
        total = str(n1 + n2)

        dummy = ListNode()
        cur = dummy
        for i in range(len(total)-1, -1, -1):
            new = ListNode()
            new.val = int(total[i])
            cur.next = new
            cur = cur.next
        
        return dummy.next
        


