# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        carry = 0

        dummy = ListNode(0)
        t = dummy

        while l1 and l2:
            r = l1.val + l2.val + carry
            carry = r // 10
            if t is None:
                t = ListNode(r % 10)
            else:
                t.next = ListNode(r % 10)
            
            l1 = l1.next
            l2 = l2.next
            t = t.next
        
        while l1:
            r = l1.val + carry
            carry = r // 10
            if t is None:
                t = ListNode(r % 10)
            else:
                t.next = ListNode(r % 10)
            l1 = l1.next
            t = t.next
        
        while l2:
            r = l2.val + carry
            carry = r // 10
            if t is None:
                t = ListNode(r % 10)
            else:
                t.next = ListNode(r % 10)
            l2 = l2.next
            t = t.next
        
        if carry:
            t.next = ListNode(carry)
        
        return dummy.next


        