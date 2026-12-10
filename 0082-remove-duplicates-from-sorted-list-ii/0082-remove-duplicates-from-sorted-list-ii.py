# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        dummy = ListNode(0,head)
        slow =dummy
        fast = head

        while fast and fast.next:
            if fast.val == fast.next.val:
                x  = fast.val
                while fast and fast.val==x:
                    fast = fast.next
                slow.next = fast
            else:
                slow = fast
                fast =fast.next
        return dummy.next
