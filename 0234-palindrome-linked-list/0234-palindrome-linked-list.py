# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def isPalindrome(self, head: ListNode | None) -> bool:
        ans = []
        if head is None:
            return False
        temp = head
        while temp:
            ans.append(temp.val)
            temp = temp.next
        start = 0
        end = len(ans)-1
        while start<end:
            if ans[start] == ans[end]:
                start+=1
                end-=1
            else:
                return False
        return True