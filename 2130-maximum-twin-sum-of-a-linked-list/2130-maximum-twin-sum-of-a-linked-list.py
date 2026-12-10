# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def pairSum(self, head: ListNode | None) -> int:
        li = []
        temp = head
        while temp:
            li.append(temp.val)
            temp = temp.next
        left = 0
        right = len(li)-1
        ans = 0
        sum = 0
        while left<right:
            sum = li[left]+li[right]
            ans = max(ans,sum)
            left+=1
            right-=1
        return ans