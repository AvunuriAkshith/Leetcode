class Solution:
    def rotateRight(self, head: ListNode | None, k: int) -> ListNode | None:

        if not head or not head.next or k == 0:
            return head

        temp = head
        count = 1

        while temp.next:
            temp = temp.next
            count += 1

        k = k % count

        if k == 0:
            return head

        temp.next = head

        steps = count - k
        temp = head

        for i in range(steps - 1):
            temp = temp.next

        new_head = temp.next
        temp.next = None

        return new_head