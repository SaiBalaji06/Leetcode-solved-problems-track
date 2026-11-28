# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        curr = head
        pre = None
        nextnode = None


        while curr is not None:
            nextnode = curr.next

            curr.next = pre

            pre = curr
            curr = nextnode

        return pre
        