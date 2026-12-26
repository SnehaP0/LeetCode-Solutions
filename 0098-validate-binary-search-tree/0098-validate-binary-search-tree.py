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

    def isValidBST(self, root: TreeNode | None) -> bool:
        list2=self.inorderTraversal(root)
        list3 = sorted(list2)
        if list3 == list2 and len(set(list2)) == len(list2):
            return True
        else:
            return False

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna