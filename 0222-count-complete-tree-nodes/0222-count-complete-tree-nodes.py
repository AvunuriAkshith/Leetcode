# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def countNodes(self, root: TreeNode | None) -> int:
        if root is None:
            return 0

        left = 0
        right = 0

        temp = root
        while temp:
            left += 1
            temp = temp.left

        temp = root
        while temp:
            right += 1
            temp = temp.right

        if left == right:
            return (2 ** left) - 1

        return 1 + self.countNodes(root.left) + self.countNodes(root.right)