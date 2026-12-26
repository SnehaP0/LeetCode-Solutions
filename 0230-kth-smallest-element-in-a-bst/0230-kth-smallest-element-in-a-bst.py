# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def inorderTraversal(self, root: TreeNode | None) -> list[int]:
        if root is None:
            return []
        list1 = []
        list1.extend(self.inorderTraversal(root.left))
        list1.append(root.val)
        list1.extend(self.inorderTraversal(root.right))
        return list1
    def kthSmallest(self, root: TreeNode | None, k: int) -> int:
        list2 = self.inorderTraversal(root)
        list2.sort()
        return list2[k-1]

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna