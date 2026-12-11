class Solution:
    def removeZeroSumSublists(self, head: ListNode | None) -> ListNode | None:

        dummy = ListNode(0)
        dummy.next = head

        prefix = 0
        mp = {}

        temp = dummy

        # First pass: Store the last occurrence of each prefix sum
        while temp:
            prefix += temp.val
            mp[prefix] = temp
            temp = temp.next

        prefix = 0
        temp = dummy

        # Second pass: Remove zero-sum sublists
        while temp:
            prefix += temp.val
            temp.next = mp[prefix].next
            temp = temp.next

        return dummy.next