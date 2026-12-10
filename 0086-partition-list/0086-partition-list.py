# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def partition(self, head: ListNode | None, x: int) -> ListNode | None:
        small = ListNode(0,None)
        large = ListNode(0,None)
        slow = small
        fast = large
        curr = head
        while curr:
            if curr.val<x:
                slow.next = curr
                slow = slow.next
            else:
                fast.next = curr
                fast = fast.next
            curr = curr.next
        fast.next = None
        slow.next = large.next
        return small.next
